import { signal } from '@angular/core';
import { TestBed } from '@angular/core/testing';
import { HttpErrorResponse } from '@angular/common/http';
import { MAT_DIALOG_DATA, MatDialog, MatDialogRef } from '@angular/material/dialog';
import { provideNoopAnimations } from '@angular/platform-browser/animations';
import { ActivatedRoute, convertToParamMap, provideRouter } from '@angular/router';
import { of } from 'rxjs';
import { Api, Row } from './core/api';
import { Configuration } from './core/configuration';
import { Role, Session } from './core/session';
import { Cancellation, canCancel, CancelKind } from './operations/cancellation';
import { TaskDetailPage } from './operations/task-detail.page';
import { PlanningPage } from './operations/planning.page';
import { CollaborationPage } from './admin/collaboration.page';
import { EnterprisePage } from './admin/enterprise.page';
import { Editor, EditData } from './shared/editor';
import { codeLabel, fieldLabel } from './shared/presentation';

const task:Row = {id:'task',title:'Synthetic task',assignee_id:'owner',version:7,completed_at:null,priority_id:'normal',objective_id:'objective',stage_id:'open',progress_percent:33.33,original_due_date:'2027-01-01',due_date:'2027-01-01',start_date:'2026-12-01',objective:{title:'Objective'},annual_plan:{title:'Plan'},collaboration:{}};
const child:Row = {id:'child',task_id:'task',title:'Synthetic child',status:'pending',version:3,completed_at:null};
const profile = (role:Role, id='owner') => ({user:signal({role,id,department_id:'department',display_name:'Synthetic person'}),has:(permission:string)=>permission==='tasks:transition' || (role==='admin'||role==='lider') && permission==='tasks:manage' || (role==='admin'||role==='gerente') && permission==='planning:manage'});
const configuration = () => ({value:signal({}),enabled:()=>false,reload:async()=>undefined});

describe('Canonical cancellation without a real backend', () => {
  for (const kind of ['plan','objective','task','subtask'] as CancelKind[]) {
    it('confirms auditable '+kind+' cancellation with the resource and parent versions', async () => {
      let data!:EditData;
      const api={command:jasmine.createSpy('command').and.resolveTo({})};
      const dialog={open:(_component:unknown,options:{data:EditData})=>{data=options.data;return {afterClosed:()=>of(true)};}};
      TestBed.configureTestingModule({providers:[{provide:Api,useValue:api},{provide:Session,useValue:profile('admin')},{provide:MatDialog,useValue:dialog}]});
      const row=kind==='subtask'?child:task;
      expect(await TestBed.inject(Cancellation).open(kind,row,kind==='subtask'?task:undefined)).toBeTrue();
      expect(data.message).toContain('trazabilidad');expect(data.confirm).toBe('Confirmar anulacion');
      expect(data.fields[0].required).toBeTrue();expect(data.fields[0].min).toBe(10);expect(data.fields[0].max).toBe(2000);
      await data.submit({reason:'Synthetic justified cancellation'});
      const root={plan:'annual-plans',objective:'objectives',task:'tasks',subtask:'subtasks'}[kind];
      expect(api.command.calls.mostRecent().args).toEqual(['/'+root+'/'+row['id']+'/cancellation',{reason:'Synthetic justified cancellation',expected_version:row['version'],...(kind==='subtask'?{expected_task_version:7}:{})}]);
    });
  }
  it('restricts cancellation visibility by role, ownership and closure', () => {
    for (const role of ['admin','gerente','lider','colaborador'] as Role[]) {
      const session=profile(role) as unknown as Session;
      expect(canCancel(session,'plan',task)).toBe(role==='admin'||role==='gerente');
      expect(canCancel(session,'objective',task)).toBe(role==='admin'||role==='gerente');
      expect(canCancel(session,'task',task)).toBe(role==='admin'||role==='lider');
      expect(canCancel(session,'subtask',child,task)).toBe(role!=='gerente');
      expect(canCancel(session,'subtask',child,{...task,completed_at:'2026-12-21T00:00:00Z'})).toBeFalse();
    }
    expect(canCancel(profile('colaborador','third') as unknown as Session,'subtask',child,task)).toBeFalse();
    expect(canCancel(profile('admin') as unknown as Session,'task',{...task,cancelled_at:'2026-12-21'})).toBeFalse();
  });
  it('confirmation blocks 409 retries and enforces a nonblank reason', async () => {
    const submit=jasmine.createSpy('submit').and.rejectWith(new HttpErrorResponse({status:409,error:{code:'FINAL_EVALUATION'}}));
    await TestBed.configureTestingModule({imports:[Editor],providers:[provideNoopAnimations(),provideRouter([]),{provide:MAT_DIALOG_DATA,useValue:{title:'Eliminar tarea',fields:[{key:'reason',label:'Motivo',type:'textarea',required:true,min:10,max:2000}],submit}},{provide:MatDialogRef,useValue:{disableClose:false,close:jasmine.createSpy('close')}}]}).compileComponents();
    const fixture=TestBed.createComponent(Editor);fixture.detectChanges();
    fixture.componentInstance.form.setValue({reason:'     '});await fixture.componentInstance.save();expect(submit).not.toHaveBeenCalled();
    fixture.componentInstance.form.setValue({reason:'Synthetic justified cancellation'});await fixture.componentInstance.save();fixture.detectChanges();
    expect(fixture.componentInstance.issue()?.conflict).toBeTrue();
    expect(fixture.nativeElement.textContent).toContain('evaluacion finalizada');
    await fixture.componentInstance.save();expect(submit).toHaveBeenCalledTimes(1);
  });
  it('collaborator detail creates and cancels own subtasks and immediately refreshes progress', async () => {
    let data!:EditData;
    let updated=false;
    const api={all:async()=>[],get:async(path:string)=>path==='/tasks/task'?{...task,progress_percent:updated?50:33.33}:path==='/catalogs/workflow'?{stages:[],transitions:[]}:{items:path.endsWith('/subtasks')&&!updated?[child]:[],next_cursor:null,uploads_configured:false},command:async()=>{updated=true;return {task:{...task,version:8,progress_percent:50}};}};
    const route={snapshot:{data:{},queryParamMap:convertToParamMap({})},paramMap:of(convertToParamMap({id:'task'}))};
    const dialog={open:(_component:unknown,options:{data:EditData})=>{data=options.data;return {afterClosed:()=>of(true)};}};
    await TestBed.configureTestingModule({imports:[TaskDetailPage],providers:[provideRouter([]),provideNoopAnimations(),{provide:ActivatedRoute,useValue:route},{provide:Api,useValue:api},{provide:Session,useValue:profile('colaborador')},{provide:Configuration,useValue:configuration()},{provide:MatDialog,useValue:dialog}]}).overrideComponent(TaskDetailPage,{add:{providers:[{provide:MatDialog,useValue:dialog}]}}).compileComponents();
    const fixture=TestBed.createComponent(TaskDetailPage);fixture.detectChanges();await fixture.whenStable();fixture.detectChanges();
    expect(fixture.nativeElement.textContent).toContain('Crear subtarea');
    expect(fixture.nativeElement.querySelector('[aria-label="Eliminar subtarea"]')).not.toBeNull();
    expect(fixture.componentInstance.canRemove(task)).toBeFalse();
    expect(fixture.componentInstance.canAddChild({...task,assignee_id:'third'})).toBeFalse();
    await fixture.componentInstance.addChild(task);await data.submit({title:'New child',start_date:'2026-12-21',due_date:'2027-01-01'});
    updated=false;await fixture.componentInstance.remove(child,task);await data.submit({reason:'Synthetic justified cancellation'});await fixture.componentInstance.load();fixture.detectChanges();
    expect(fixture.componentInstance.task()?.['progress_percent']).toBe(50);
    expect(fixture.componentInstance.children().length).toBe(0);
  });
  for (const editable of [true,false]) {
    it('objective department editor is '+(editable?'enabled without tasks':'disabled with historical tasks'), async () => {
      let data!:EditData;
      const objective={id:'objective',title:'Objective',description:'',department_id:'department',version:7,can_change_department:editable};
      const api={all:async()=>[{id:'department',name:'Department'}],get:async()=>objective,command:jasmine.createSpy('command').and.resolveTo({})};
      const route={snapshot:{data:{kind:'objectives'},queryParamMap:convertToParamMap({})},paramMap:of(convertToParamMap({}))};
      const dialog={open:(_component:unknown,options:{data:EditData})=>{data=options.data;return {afterClosed:()=>of(false)};}};
      await TestBed.configureTestingModule({imports:[PlanningPage],providers:[provideRouter([]),provideNoopAnimations(),{provide:ActivatedRoute,useValue:route},{provide:Api,useValue:api},{provide:Session,useValue:profile('gerente')},{provide:Configuration,useValue:configuration()},{provide:MatDialog,useValue:dialog}]}).overrideComponent(PlanningPage,{add:{providers:[{provide:MatDialog,useValue:dialog}]}}).compileComponents();
      const fixture=TestBed.createComponent(PlanningPage);await fixture.componentInstance.edit(objective);
      const department=data.fields.find(field=>field.key==='department_id')!;expect(department.disabled).toBe(!editable);
      expect(department.hint).toContain(editable?'no hay tareas':'incluidas las anuladas');
      await data.submit({title:'Updated',description:'',department_id:'department'});
      expect(api.command.calls.mostRecent().args[1].expected_version).toBe(7);
    });
  }
  it('secondary direct actions keep versions, immutable payloads and reason', async () => {
    let data!:EditData;
    const api={all:async()=>[],command:jasmine.createSpy('command').and.resolveTo({impacted_count:0})};
    const dialog={open:(_component:unknown,options:{data:EditData})=>{data=options.data;return {afterClosed:()=>of(false)};}};
    await TestBed.configureTestingModule({imports:[CollaborationPage],providers:[provideRouter([]),provideNoopAnimations(),{provide:Api,useValue:api},{provide:Session,useValue:profile('admin')},{provide:Configuration,useValue:configuration()},{provide:MatDialog,useValue:dialog}]}).compileComponents();
    const fixture=TestBed.createComponent(CollaborationPage);fixture.detectChanges();await fixture.whenStable();
    for (const kind of ['tag','template','schedule','field'] as const) {
      const row:Row={id:kind,version:4,is_active:true,active:true,enabled:true,label:'Label',name:'Name',scope_kind:'organization',department_id:null,color_code:'forest',entity_type:'task',template_version:{payload:{title:'Preserved'}}};
      fixture.componentInstance.deactivate(kind,row);expect(data.message).toContain('conservan');
      await data.submit({reason:'Synthetic justified deactivation'});
      const body=api.command.calls.mostRecent().args[1];expect(body.expected_version).toBe(4);expect(body.reason).toBe('Synthetic justified deactivation');
      expect(kind==='field'?body.active:kind==='schedule'?body.enabled:body.is_active).toBeFalse();
      if (kind==='template') expect(body.payload).toEqual({title:'Preserved'});
    }
  });
  it('holiday direct archive preserves date and requires reauthentication', async () => {
    let data!:EditData;
    const api={all:async()=>[],get:async()=>({}),command:jasmine.createSpy('command').and.resolveTo({})};
    const dialog={open:(_component:unknown,options:{data:EditData})=>{data=options.data;return {afterClosed:()=>of(false)};}};
    await TestBed.configureTestingModule({imports:[EnterprisePage],providers:[provideRouter([]),provideNoopAnimations(),{provide:Api,useValue:api},{provide:Session,useValue:profile('admin')},{provide:Configuration,useValue:configuration()},{provide:MatDialog,useValue:dialog}]}).compileComponents();
    const fixture=TestBed.createComponent(EnterprisePage);fixture.componentInstance.selectedCalendar.set({id:'calendar'});
    fixture.componentInstance.archiveHoliday({id:'holiday',version:2,is_active:true,holiday_date:'2027-01-01',name:'Synthetic holiday'});
    expect(data.fields.find(field=>field.key==='current_password')?.required).toBeTrue();
    await data.submit({current_password:'synthetic-only',reason:'Synthetic justified archive'});
    expect(api.command.calls.mostRecent().args[1]).toEqual({current_password:'synthetic-only',reason:'Synthetic justified archive',holiday_date:'2027-01-01',name:'Synthetic holiday',is_active:false,expected_version:2});
  });
  it('new history and cancellation fields never present raw English codes', () => {
    expect(codeLabel('task_cancelled')).toBe('Tarea anulada');expect(codeLabel('subtask_cancelled')).toBe('Subtarea anulada');
    expect(fieldLabel('cancel_reason')).toBe('Motivo de anulacion');expect(fieldLabel('cancelled_at')).toBe('Fecha de anulacion');
  });
});