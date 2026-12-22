import { signal } from '@angular/core';
import { TestBed } from '@angular/core/testing';
import { MatDialog, MAT_DIALOG_DATA, MatDialogRef } from '@angular/material/dialog';
import { provideNoopAnimations } from '@angular/platform-browser/animations';
import { of } from 'rxjs';
import { EnterprisePage } from './admin/enterprise.page';
import { Api, Row } from './core/api';
import { Configuration } from './core/configuration';
import { Session } from './core/session';
import { Evidence } from './operations/evidence';
import { EvidenceFormat, EvidenceUpload } from './operations/evidence-upload';
import { EditData } from './shared/editor';

const pdf:EvidenceFormat={code:'pdf',label:'PDF',media_type:'application/pdf',extensions:['.pdf']};
const txt:EvidenceFormat={code:'txt',label:'Texto UTF-8',media_type:'text/plain',extensions:['.txt']};
const task:Row={id:'task',version:7,completed_at:null};

describe('Evidence policy and dynamic upload metadata',()=>{
  it('presents all 21 curated codes grouped in policy and destination options',()=>{
    let data!:EditData;
    const dialog={open:(_component:unknown,options:{data:EditData})=>{data=options.data;return {afterClosed:()=>of(false)};}};
    TestBed.configureTestingModule({providers:[{provide:Api,useValue:{}},{provide:MatDialog,useValue:dialog},{provide:Configuration,useValue:{logo:signal(null),reload:async()=>{}}}]});
    const codes=['pdf','png','jpeg','docx','xlsx','pptx','csv','txt','webp','gif','tiff','odt','ods','odp','md','rtf','log','tsv','json','yaml','xml'];
    const catalog=codes.map(code=>({code,label:code.toUpperCase(),media_type:'application/'+code,extensions:['.'+code],category:['png','jpeg','webp','gif','tiff'].includes(code)?'Imagenes':'Documentacion'}));
    const fixture=TestBed.createComponent(EnterprisePage);
    fixture.componentInstance.data.set({evidence_policy:{catalog,allowed_types:['pdf'],evidence_max_bytes:1024,version:1,size_version:1}});
    fixture.componentInstance.evidencePolicy();
    const selected=data.fields.find(field=>field.key==='allowed_types')!.options!;
    expect(selected.length).toBe(21);expect(new Set(selected.map(option=>option.value)).size).toBe(21);
    expect(selected.find(option=>option.value==='webp')!.label).toContain('Imagenes:');
    expect(data.validate?.({allowed_types:[]})).toContain('al menos');
    fixture.componentInstance.provider('s3');
    expect(data.fields.find(field=>field.key==='allowed_mime')!.options!.length).toBe(21);
    fixture.destroy();
  });
  it('configures curated types and the shared byte limit with reauthentication and two versions',async()=>{
    let data!:EditData;
    const api={command:jasmine.createSpy('command').and.resolveTo({})};
    const dialog={open:(_component:unknown,options:{data:EditData})=>{data=options.data;return {afterClosed:()=>of(false)};}};
    TestBed.configureTestingModule({providers:[{provide:Api,useValue:api},{provide:MatDialog,useValue:dialog},{provide:Configuration,useValue:{logo:signal(null),reload:async()=>{}}}]});
    const fixture=TestBed.createComponent(EnterprisePage);
    fixture.componentInstance.data.set({evidence_policy:{catalog:[pdf,txt],allowed_types:['pdf'],evidence_max_bytes:1048576,version:2,size_version:4}});
    fixture.componentInstance.evidencePolicy();
    expect(data.fields.find(field=>field.key==='allowed_types')?.type).toBe('multi');
    expect(data.fields.find(field=>field.key==='allowed_types')?.options?.map(option=>option.value)).toEqual(['pdf','txt']);
    expect(data.fields.find(field=>field.key==='current_password')?.required).toBeTrue();
    expect(data.fields.find(field=>field.key==='reason')?.required).toBeTrue();
    expect(data.validate?.({allowed_types:[]})).toContain('al menos');
    expect(fixture.componentInstance.evidenceBytes()).toBe(1048576);
    await data.submit({allowed_types:['txt'],evidence_max_bytes:2048,current_password:'synthetic',reason:'Synthetic policy reason'});
    expect(api.command).toHaveBeenCalledWith('/admin/evidence-policy',{allowed_types:['txt'],evidence_max_bytes:2048,current_password:'synthetic',reason:'Synthetic policy reason',expected_version:2,expected_size_version:4},'PUT');
    fixture.destroy();
  });
  it('refreshes accept and help and discards a file disallowed by new metadata',async()=>{
    let formats=[pdf],maximum=2048;
    const api={get:async()=>({items:[],uploads_configured:true,upload_limit_bytes:maximum,allowed_types:formats,accept:formats.flatMap(item=>item.extensions).join(',')})};
    await TestBed.configureTestingModule({imports:[Evidence],providers:[provideNoopAnimations(),{provide:Api,useValue:api},{provide:MatDialog,useValue:{open:()=>({afterClosed:()=>of(false)})}},{provide:Session,useValue:{has:()=>true}}]}).compileComponents();
    const fixture=TestBed.createComponent(Evidence);fixture.componentRef.setInput('task',task);fixture.detectChanges();await fixture.whenStable();fixture.detectChanges();
    expect(fixture.nativeElement.querySelector('input[type=file]').accept).toBe('.pdf');
    const file=new File(['%PDF synthetic'],'old.pdf',{type:'application/pdf'});
    fixture.componentInstance.choose({target:{files:[file],value:'old.pdf'}} as unknown as Event);
    expect(fixture.componentInstance.file()).toBe(file);
    formats=[txt];maximum=1024;await fixture.componentInstance.load();fixture.detectChanges();
    expect(fixture.nativeElement.querySelector('input[type=file]').accept).toBe('.txt');
    expect(fixture.nativeElement.textContent).toContain('Texto UTF-8');
    expect(fixture.nativeElement.textContent).toContain('1024 bytes');
    expect(fixture.componentInstance.file()).toBeNull();fixture.destroy();
  });
  it('keeps upload closed when effective types are missing',async()=>{
    const api={get:async()=>({items:[],uploads_configured:true,upload_limit_bytes:1024})};
    await TestBed.configureTestingModule({imports:[Evidence],providers:[provideNoopAnimations(),{provide:Api,useValue:api},{provide:MatDialog,useValue:{}},{provide:Session,useValue:{has:()=>true}}]}).compileComponents();
    const fixture=TestBed.createComponent(Evidence);fixture.componentRef.setInput('task',task);fixture.detectChanges();await fixture.whenStable();fixture.detectChanges();
    expect(fixture.componentInstance.configured()).toBeFalse();
    expect(fixture.nativeElement.querySelector('input[type=file]')).toBeNull();fixture.destroy();
  });
  it('accepts enabled UTF-8 by extension when browser MIME is empty and rejects disabled files',async()=>{
    const data={task,limit:1024,validationLabel:'Active provider',formats:[txt],accept:'.txt'};
    await TestBed.configureTestingModule({imports:[EvidenceUpload],providers:[provideNoopAnimations(),{provide:Api,useValue:{}},{provide:MAT_DIALOG_DATA,useValue:data},{provide:MatDialogRef,useValue:{close:()=>{}}}]}).compileComponents();
    const fixture=TestBed.createComponent(EvidenceUpload);fixture.detectChanges();
    const file=new File(['valid text'],'new.txt');
    fixture.componentInstance.choose({target:{files:[file],value:'new.txt'}} as unknown as Event);
    expect(fixture.componentInstance.file()).toBe(file);
    fixture.componentInstance.choose({target:{files:[new File(['data'],'wrong.js')],value:'wrong.js'}} as unknown as Event);
    expect(fixture.componentInstance.file()).toBeNull();expect(fixture.componentInstance.invalid()).toBeTruthy();fixture.destroy();
  });
});