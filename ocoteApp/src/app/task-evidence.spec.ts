import { signal } from '@angular/core';
import { TestBed } from '@angular/core/testing';
import { MAT_DIALOG_DATA, MatDialog, MatDialogRef } from '@angular/material/dialog';
import { provideNoopAnimations } from '@angular/platform-browser/animations';
import { provideRouter } from '@angular/router';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { of } from 'rxjs';
import { Api, Row } from './core/api';
import { Session } from './core/session';
import { Transition } from './operations/transition';
import { Evidence } from './operations/evidence';
import { EvidenceUpload } from './operations/evidence-upload';
import { EditData, Editor } from './shared/editor';
import { RICH_PREFIX, RichText, safeLink } from './shared/rich-text';
import { RichTextEditor } from './shared/rich-text-editor';
import { evidenceRequirementField } from './operations/tasks.page';

const task: Row = {id:'task',title:'Synthetic task',stage_id:'open',version:7,completed_at:null};
const formats=[{code:'pdf',label:'PDF',media_type:'application/pdf',extensions:['.pdf']}];
describe('Task rich text and evidence contracts without real backend', () => {
  it('replacement uses task version and encoded auditable reason on the actual HttpClient', async () => {
    TestBed.configureTestingModule({providers:[provideHttpClient(),provideHttpClientTesting()]});
    const api=TestBed.inject(Api),http=TestBed.inject(HttpTestingController);
    const file=new File(['%PDF synthetic'],'new.pdf',{type:'application/pdf'});
    const result=api.replaceEvidence(task,{id:'file'},file,'Correccion de evidencia');
    const request=http.expectOne('/api/v1/evidence/file/replacement?expected_version=7');
    expect(request.request.body).toBe(file);
    expect(request.request.headers.get('X-Evidence-Reason')).toBe('Correccion%20de%20evidencia');
    request.flush({evidence:{id:'replacement'},task:{...task,version:8}});
    expect((await result)['task']).toEqual({...task,version:8});http.verify();
  });
  it('uses five rows and next_cursor for stage evidence, never limit100', async () => {
    const reads: {path:string;query?:Record<string,string>}[] = [];
    let data!: EditData;
    const api = {get:async (path:string,query?:Record<string,string>) => {
      reads.push({path,query});
      return path === '/catalogs/workflow'
        ? {stages:[{id:'done',name:'Completado',requires_evidence:true}],transitions:[{from_stage_id:'open',to_stage_id:'done'}]}
        : {items:[{id:'file1',original_name:'One.pdf'}],next_cursor:'next',uploads_configured:false};
    },all:async (_path:string,query:Record<string,string>) => {expect(query['cursor']).toBe('next');return [{id:'file2',original_name:'Two.pdf'}];},command:jasmine.createSpy('command').and.resolveTo({})};
    const dialog = {open:(_component:unknown,options:{data:EditData}) => {data=options.data;return {afterClosed:()=>of(false)};}};
    TestBed.configureTestingModule({providers:[{provide:Api,useValue:api},{provide:MatDialog,useValue:dialog},{provide:Session,useValue:{has:()=>true}}]});
    await TestBed.inject(Transition).open(task,'done');
    expect(reads.find(read=>read.path.endsWith('/evidence'))?.query?.['limit']).toBe('5');
    expect(data.fields.find(field=>field.key==='evidence_ids')?.options?.length).toBe(2);
    await data.submit({evidence_ids:['file2']});
    expect(api.command.calls.mostRecent().args[1].expected_version).toBe(7);
  });
  it('uploads from transition and uses the returned task version, not the old version', async () => {
    let data!: EditData;
    const api = {get:async (path:string) => path === '/catalogs/workflow'
      ? {stages:[{id:'done',name:'Completado',requires_evidence:true}],transitions:[{from_stage_id:'open',to_stage_id:'done'}]}
      : {items:[],uploads_configured:true,upload_limit_bytes:1024,allowed_types:formats,accept:'.pdf',validation_label:'Verificado'},command:jasmine.createSpy('command').and.resolveTo({})};
    const dialog = {open:(component:unknown,options:{data:EditData}) => {
      if (component===EvidenceUpload) return {afterClosed:()=>of({evidence:{id:'new',original_name:'New.pdf'},task:{...task,version:8}})};
      data=options.data;return {afterClosed:()=>of(false)};
    }};
    TestBed.configureTestingModule({providers:[{provide:Api,useValue:api},{provide:MatDialog,useValue:dialog},{provide:Session,useValue:{has:()=>true}}]});
    await TestBed.inject(Transition).open(task,'done');
    const values = await data.actions![0].run();
    expect(values).toEqual({evidence_ids:['new']});
    await data.submit(values!);
    expect(api.command.calls.mostRecent().args[1].expected_version).toBe(8);
  });
  it('renders only safe structured formatting and keeps legacy HTML literal', async () => {
    await TestBed.configureTestingModule({imports:[RichText]}).compileComponents();
    const fixture=TestBed.createComponent(RichText);
    fixture.componentRef.setInput('value',RICH_PREFIX+JSON.stringify({blocks:[{kind:'heading',runs:[{text:'Formatted',bold:true,italic:true},{text:'Bad <img src=x onerror=alert(1)>',href:'javascript:alert(1)'},{text:'Safe',href:'https://example.invalid'}]}]}));
    fixture.detectChanges();
    expect(fixture.nativeElement.querySelector('h3 .bold.italic')).not.toBeNull();
    expect(fixture.nativeElement.querySelectorAll('a').length).toBe(1);
    expect(fixture.nativeElement.querySelector('a').getAttribute('rel')).toBe('noopener noreferrer');
    expect(fixture.nativeElement.querySelector('img,script,iframe')).toBeNull();
    fixture.componentRef.setInput('value','<script>alert(1)</script>');fixture.detectChanges();
    expect(fixture.nativeElement.textContent).toContain('<script>alert(1)</script>');
    expect(fixture.nativeElement.querySelector('script')).toBeNull();
    expect(safeLink('https://user:password@example.invalid')).toBeUndefined();
  });
  it('editor serializes whitelisted nodes and rejects script/image/link attributes', async () => {
    await TestBed.configureTestingModule({imports:[RichTextEditor],providers:[provideNoopAnimations()]}).compileComponents();
    const fixture=TestBed.createComponent(RichTextEditor);fixture.detectChanges();
    const values:string[]=[];fixture.componentInstance.registerOnChange(value=>values.push(value));
    const surface=fixture.nativeElement.querySelector('[contenteditable]') as HTMLElement;
    const heading=document.createElement('h3'),bold=document.createElement('b'),bad=document.createElement('a');
    bold.textContent='Safe heading';heading.append(bold);bad.textContent='unsafe link';bad.href='javascript:alert(1)';
    const script=document.createElement('script');script.type='application/json';script.textContent='malicious content';
    surface.replaceChildren(heading,bad,script);fixture.componentInstance.capture();
    const value=values.at(-1)!;
    expect(value).toContain('"kind":"heading"');expect(value).toContain('"bold":true');
    expect(value).not.toContain('javascript:');expect(value).not.toContain('malicious content');
    fixture.componentInstance.writeValue('Legacy plain text');expect(surface.textContent).toBe('Legacy plain text');
  });
  it('reopened numbered and bullet lists preserve consecutive items and round-trip', async () => {
    await TestBed.configureTestingModule({imports:[RichTextEditor],providers:[provideNoopAnimations()]}).compileComponents();
    const fixture=TestBed.createComponent(RichTextEditor);fixture.detectChanges();
    const blocks=[
      {kind:'number',runs:[{text:'First'}]},
      {kind:'number',runs:[{text:'Second'}]},
      {kind:'paragraph',runs:[{text:'Between lists'}]},
      {kind:'number',runs:[{text:'Restart'}]},
      {kind:'bullet',runs:[{text:'Bullet one'}]},
      {kind:'bullet',runs:[{text:'Bullet two'}]},
    ];
    fixture.componentInstance.writeValue(RICH_PREFIX+JSON.stringify({blocks}));
    const surface=fixture.nativeElement.querySelector('[contenteditable]') as HTMLElement;
    expect(surface.querySelectorAll('ol').length).toBe(2);
    expect(surface.querySelector('ol')?.children.length).toBe(2);
    expect(surface.querySelectorAll('ul').length).toBe(1);
    expect(surface.querySelector('ul')?.children.length).toBe(2);
    let saved='';fixture.componentInstance.registerOnChange(value=>saved=value);
    fixture.componentInstance.capture();expect(JSON.parse(saved.slice(RICH_PREFIX.length))).toEqual({blocks});
  });
  it('editor fits a 360px surface and exposes focus, disabled and touched states', async () => {
    await TestBed.configureTestingModule({imports:[RichTextEditor],providers:[provideNoopAnimations()]}).compileComponents();
    const fixture=TestBed.createComponent(RichTextEditor);fixture.detectChanges();
    const host=fixture.nativeElement as HTMLElement;host.style.width='360px';document.body.append(host);
    try {
      const surface=host.querySelector('[contenteditable]') as HTMLElement;
      const toolbar=host.querySelector('[role="toolbar"]') as HTMLElement;
      expect(toolbar.getAttribute('aria-label')).toBe('Formato de descripcion');
      expect(surface.getAttribute('role')).toBe('textbox');
      expect(surface.getAttribute('aria-multiline')).toBe('true');
      surface.focus();expect(document.activeElement).toBe(surface);
      const touched=jasmine.createSpy('touched');fixture.componentInstance.registerOnTouched(touched);
      surface.dispatchEvent(new FocusEvent('blur'));expect(touched).toHaveBeenCalledTimes(1);
      fixture.componentInstance.writeValue('SyntheticLongWord'.repeat(80));
      const bounds=host.getBoundingClientRect();
      for (const element of host.querySelectorAll('button,.surface')) {
        const box=element.getBoundingClientRect();
        expect(box.left).toBeGreaterThanOrEqual(bounds.left-1);
        expect(box.right).toBeLessThanOrEqual(bounds.right+1);
      }
      expect(surface.scrollWidth).toBeLessThanOrEqual(surface.clientWidth+1);
      fixture.componentInstance.setDisabledState(true);fixture.detectChanges();
      expect(surface.getAttribute('contenteditable')).toBe('false');
      expect(surface.getAttribute('aria-disabled')).toBe('true');
      expect([...host.querySelectorAll('button')].every(button=>button.disabled)).toBeTrue();
    } finally {fixture.destroy();host.remove();}
  });
  it('detail exposes auditable metadata/removal and replacement without stale submit', async () => {
    let data!: EditData;
    const api={get:async ()=>({items:[{id:'file',original_name:'One.pdf'}],upload_limit_bytes:1024,uploads_configured:true,allowed_types:formats,accept:'.pdf'}),command:jasmine.createSpy('command').and.resolveTo({})};
    const dialog={open:(_component:unknown,options:{data:EditData})=>{data=options.data;return {afterClosed:()=>of(false)};}};
    await TestBed.configureTestingModule({imports:[Evidence],providers:[provideNoopAnimations(),{provide:Api,useValue:api},{provide:MatDialog,useValue:dialog},{provide:Session,useValue:{has:()=>true,user:signal(null)}}]}).compileComponents();
    const fixture=TestBed.createComponent(Evidence);fixture.componentRef.setInput('task',task);fixture.detectChanges();await fixture.whenStable();fixture.detectChanges();
    expect(fixture.nativeElement.textContent).toContain('Cargar evidencia');expect(fixture.nativeElement.textContent).toContain('Modificar');expect(fixture.nativeElement.textContent).toContain('Eliminar');
    await fixture.componentInstance.remove({id:'file'});expect(data.title).toBe('Eliminar evidencia');
    await data.submit({reason:'Synthetic removal reason'});
    expect(api.command.calls.mostRecent().args).toEqual(['/evidence/file/withdrawals',{reason:'Synthetic removal reason',expected_version:7}]);
    await fixture.componentInstance.modify({id:'file'});expect(data.actions![0].label).toBe('Reemplazar archivo');
    await data.submit({description:'New annotation',reason:'Synthetic annotation reason'});
    expect(api.command.calls.mostRecent().args[0]).toBe('/evidence/file/metadata');
    fixture.componentRef.setInput('task',{...task,completed_at:'2026-12-21T00:00:00Z'});fixture.detectChanges();
    expect(fixture.nativeElement.textContent).not.toContain('Modificar');
  });
  it('upload sends scanned file through existing endpoint and blocks 409 retries', async () => {
    const uploaded={evidence:{id:'new'},task:{...task,version:8}};
    const api={upload:jasmine.createSpy('upload').and.resolveTo(uploaded)};
    const ref={close:jasmine.createSpy('close'),disableClose:false};
    await TestBed.configureTestingModule({imports:[EvidenceUpload],providers:[provideNoopAnimations(),{provide:Api,useValue:api},{provide:MatDialogRef,useValue:ref},{provide:MAT_DIALOG_DATA,useValue:{task,limit:1024,validationLabel:'Configured scanner',formats,accept:'.pdf'}}]}).compileComponents();
    const fixture=TestBed.createComponent(EvidenceUpload);fixture.detectChanges();
    const file=new File(['%PDF synthetic'],'synthetic.pdf',{type:'application/pdf'});
    fixture.componentInstance.file.set(file);await fixture.componentInstance.upload();
    expect(api.upload).toHaveBeenCalledWith(task,file);expect(ref.close).toHaveBeenCalledWith(uploaded);
    fixture.componentInstance.issue.set({conflict:true} as never);await fixture.componentInstance.upload();
    expect(api.upload).toHaveBeenCalledTimes(1);
  });
  it('0016 renders a false-default checkbox and sends boolean task evidence values', async () => {
    const submit=jasmine.createSpy('submit').and.resolveTo({});
    const ref={close:jasmine.createSpy('close'),disableClose:false};
    await TestBed.configureTestingModule({imports:[Editor],providers:[provideNoopAnimations(),
      {provide:MAT_DIALOG_DATA,useValue:{title:'Crear tarea',fields:[evidenceRequirementField()],submit}},
      {provide:MatDialogRef,useValue:ref},
    ]}).compileComponents();
    const fixture=TestBed.createComponent(Editor);fixture.detectChanges();
    expect(fixture.nativeElement.querySelector('mat-checkbox').textContent).toContain('Requiere evidencia para completar');
    const field=fixture.componentInstance.form.controls['requires_evidence'];
    expect(field.value).toBeFalse();
    field.setValue(true);await fixture.componentInstance.save();
    expect(submit).toHaveBeenCalledWith({requires_evidence:true});
    expect(evidenceRequirementField().help).toContain('No bloquea etapas intermedias');
  });
  for (const [taskRequired,stageRequired,kind,required] of [
    [false,false,'completed',false], [true,false,'completed',true],
    [true,false,'open',false], [false,true,'open',true],
    [false,true,'completed',true], [true,true,'completed',true],
  ] as const) {
    it(`0016 transition enforces task=${taskRequired}, stage=${stageRequired}, kind=${kind}`, async () => {
      const captured:EditData={title:'',fields:[],submit:async ()=>({})};
      const api={get:jasmine.createSpy('get').and.callFake(async (path:string) => path === '/catalogs/workflow'
        ? {stages:[{id:'done',name:'Destino',kind,requires_evidence:stageRequired}],transitions:[{from_stage_id:'open',to_stage_id:'done'}]}
        : {items:[{id:'verified',original_name:'Verified.pdf'}],uploads_configured:false}),
        command:jasmine.createSpy('command').and.resolveTo({})};
      const dialog={open:(_component:unknown,options:{data:EditData})=>{Object.assign(captured,options.data);return {afterClosed:()=>of(false)};}};
      await TestBed.configureTestingModule({imports:[Editor],providers:[provideNoopAnimations(),provideRouter([]),
        {provide:Api,useValue:api},{provide:MatDialog,useValue:dialog},{provide:Session,useValue:{has:()=>true}},
        {provide:MAT_DIALOG_DATA,useValue:captured},{provide:MatDialogRef,useValue:{close:()=>{}}},
      ]}).compileComponents();
      await TestBed.inject(Transition).open({...task,requires_evidence:taskRequired},'done');
      const fixture=TestBed.createComponent(Editor);fixture.detectChanges();
      expect(!!captured.fields.find(field=>field.key==='evidence_ids')?.required).toBe(required);
      expect(!!captured.evidenceLink).toBe(required);
      expect(api.get.calls.allArgs().filter(args=>args[0].endsWith('/evidence')).length).toBe(required ? 1 : 0);
      expect(fixture.componentInstance.form.invalid).toBe(required);
      if (required) fixture.componentInstance.form.controls['evidence_ids'].setValue(['verified']);
      expect(fixture.componentInstance.form.valid).toBeTrue();
      await fixture.componentInstance.save();
      expect(api.command.calls.mostRecent().args[1].expected_version).toBe(7);
      if (required) expect(api.command.calls.mostRecent().args[1].evidence_ids).toEqual(['verified']);
    });
  }
  it('0016 task-required closing reports missing evidence and disabled uploads without bypass', async () => {
    let data!:EditData;
    const api={get:async (path:string)=>path==='/catalogs/workflow'
      ? {stages:[{id:'done',name:'Completado',kind:'completed',requires_evidence:false}],transitions:[{from_stage_id:'open',to_stage_id:'done'}]}
      : {items:[],uploads_configured:false}};
    const dialog={open:(_component:unknown,options:{data:EditData})=>{data=options.data;return {afterClosed:()=>of(false)};}};
    TestBed.configureTestingModule({providers:[{provide:Api,useValue:api},{provide:MatDialog,useValue:dialog},{provide:Session,useValue:{has:()=>true}}]});
    await TestBed.inject(Transition).open({...task,requires_evidence:true},'done');
    expect(data.message).toContain('No hay evidencias verificadas');
    expect(data.message).toContain('Las cargas no estan habilitadas');
    expect(data.fields.find(field=>field.key==='evidence_ids')?.required).toBeTrue();
    expect(data.actions).toEqual([]);
  });
});