const fs = require('node:fs');
const path = require('node:path');
const Module = require('node:module');
const ts = require('typescript');

delete process.env.PGPASSWORD;
process.env.OCOTE_RUN_PG_TESTS = '0';
const original = path.resolve('backend/tools/f12_visual.cjs');
let source = fs.readFileSync(original, 'utf8');
const tree = ts.createSourceFile(original, source, ts.ScriptTarget.Latest, true, ts.ScriptKind.JS);
const replacements = [];
function visit(node) {
  if (ts.isFunctionDeclaration(node) && node.name?.text === 'synthetic') replacements.push({
    start: node.getStart(tree), end: node.end, text: `
    let f13Cancelled=false, f13TasksBound=false;
    function synthetic(route,method) {
      const plan={id:identity(20),title:'Plan sintetico de revision',horizon_type:'annual',start_date:'2026-01-01',due_date:'2027-12-31',status:'active',version:7,progress_percent:33.33};
      const objective={id:identity(30),annual_plan_id:plan.id,department_id:department,title:'Objetivo sintetico de revision',description:'Descripcion sintetica',horizon_type:'annual',start_date:plan.start_date,due_date:plan.due_date,version:7,can_change_department:!f13TasksBound,progress_percent:33.33};
      const task={id:identity(40),title:'Tarea sintetica de revision',description:'Descripcion de texto plano conservada',objective_id:objective.id,assignee_id:actor,stage_id:identity(60),priority_id:identity(61),version:f13Cancelled?8:7,start_date:'2026-12-01',due_date:'2027-01-01',original_due_date:'2027-01-01',completed_at:null,progress_percent:f13Cancelled?50:33.33,punctuality_status:'pending',baseline_punctuality_status:'pending',collaboration:{},objective,annual_plan:plan,priority:{id:identity(61),name:'Normal'}};
      const child=index=>({id:identity(50+index),task_id:task.id,title:'Subtarea sintetica '+index,start_date:'2026-12-01',due_date:'2027-01-01',original_due_date:'2027-01-01',status:index===0?'completed':'pending',completed_at:index===0?moment:null,version:3,punctuality_status:'pending'});
      if(route.startsWith('/subtasks/')&&route.endsWith('/cancellation')&&method==='POST'){f13Cancelled=true;return {status:200,data:{subtask:child(1),task:{...task,version:8,progress_percent:50}}};}
      let data;
      if(route==='/setup-mode')data={mode:'runtime'};
      else if(route==='/auth/csrf')data={csrf_token:'synthetic'};
      else if(route==='/auth/refresh')data={access_token:'synthetic',csrf_token:'synthetic',expires_in:900};
      else if(route==='/auth/me')data={id:actor,department_id:department,role,display_name:'Revision sintetica0013',permissions:role==='admin'?['administration:manage','planning:manage','tasks:manage','tasks:transition','dates:decide']:role==='colaborador'?['tasks:transition']:['planning:manage','dates:decide']};
      else if(route==='/configuration')data={revision:13,branding:{token_overrides:{}},flags:{subtasks:true,comments:true,tags:true,custom_fields:true,templates:true,recurrence:true,dependencies:true,impediments:true},page_sizes:[5,10,20,50]};
      else if(route==='/annual-plans')data=pageOf([plan]);
      else if(route==='/annual-plans/'+plan.id)data=plan;
      else if(route==='/objectives')data=pageOf([objective]);
      else if(route==='/objectives/'+objective.id)data=objective;
      else if(route==='/tasks')data=pageOf([task]);
      else if(route==='/tasks/'+task.id)data=task;
      else if(route==='/tasks/'+task.id+'/subtasks')data=pageOf(f13Cancelled?[child(0),child(2)]:[child(0),child(1),child(2)]);
      else if(route.endsWith('/evidence'))data={...pageOf([]),uploads_configured:false,upload_limit_bytes:1048576};
      else if(route.endsWith('/metadata'))data={fields:[],values:[],tags:[],tag_ids:[]};
      else if(route.startsWith('/tasks/')&&(route.endsWith('/dependencies')||route.endsWith('/impediments')))data={...pageOf([]),plan_version:7};
      else if(route.endsWith('/comments')||route.endsWith('/history'))data=pageOf([]);
      else if(route==='/catalogs/workflow')data={stages:[{id:identity(60),name:'Abierta',kind:'open'}],transitions:[]};
      else if(route==='/catalogs/horizons')data=pageOf([{id:identity(70),code:'annual',name:'Anual'}]);
      else if(route==='/catalogs/priorities')data=pageOf([{id:identity(61),name:'Normal'}]);
      else if(route==='/catalogs/assignees')data=pageOf([{id:actor,display_name:'Persona sintetica'}]);
      else if(route==='/catalogs/departments'||route==='/departments')data=pageOf([{id:department,name:'Departamento sintetico'}]);
      else if(route==='/collaboration/custom-fields')data=pageOf([{id:identity(80),label:'Campo sintetico',key:'field',data_type:'text',entity_type:'task',active:true,version:3,options:[]}]);
      else if(route==='/collaboration/tags')data=pageOf([{id:identity(81),label:'Etiqueta sintetica',color_code:'forest',is_active:true,version:3}]);
      else if(route==='/collaboration/templates')data=pageOf([{id:identity(82),name:'Plantilla sintetica',entity_type:'task',is_active:true,current_version:1,version:3,template_version:{id:identity(83),payload:{title:'Nueva tarea sintetica'}}}]);
      else if(route==='/collaboration/recurrence-schedules')data=pageOf([{id:identity(84),frequency:'daily',start_date:'2026-12-01',enabled:true,version:3}]);
      else if(route==='/collaboration/service-principals')data=pageOf([]);
      else if(route==='/admin/configuration')data={security_policy:{version:1,page_sizes:[5,10,20,50]},branding:{token_overrides:{}}};
      else if(route==='/admin/calendars')data=pageOf([{id:identity(90),name:'Calendario sintetico',scope_kind:'organization',version:1}]);
      else if(route==='/admin/object-storage')data=pageOf([]);
      else if(route==='/admin/calendars/'+identity(90)+'/holidays')data=pageOf([{id:identity(91),name:'Festivo sintetico',holiday_date:'2027-01-01',is_active:true,version:2}]);
      else throw Error('Unexpected F13 synthetic API: '+method+' '+route);
      return {status:200,data};
    }`});
  if (ts.isForOfStatement(node) && node.expression.getText(tree) === '[1280, 360]') replacements.push({
    start: node.getStart(tree), end: node.end, text: `
    for(const width of [1280,360]) {
      await page('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});
      role='admin'; f13Cancelled=false;f13TasksBound=false;
      await navigate('/planes','document.querySelector("tbody tr")');await inspect('plans-list-'+width);
      await click(control('Editar registro'));await wait('document.querySelector("mat-dialog-container")');await inspect('plan-editor-'+width);await close();
      await click(control('Eliminar registro'));await wait('document.querySelector("mat-dialog-container textarea")');await inspect('plan-cancellation-'+width);await close();
      await navigate('/objetivos','document.querySelector("tbody tr")');await inspect('objectives-list-'+width);
      await click(control('Editar registro'));await wait('document.querySelector("mat-dialog-container mat-select")');await inspect('objective-department-enabled-'+width);await close();
      f13TasksBound=true;await navigate('/objetivos/'+identity(30),'document.body.innerText.includes("Descripcion sintetica")');
      await click(button('Editar'));await wait('document.querySelector("mat-dialog-container mat-select[aria-disabled=true]")');await inspect('objective-department-disabled-'+width);await close();
      await navigate('/tareas','document.querySelector("tbody tr")');await inspect('tasks-list-'+width);
      await click(control('Editar tarea'));await wait('document.querySelector("mat-dialog-container [contenteditable]")');await inspect('task-rich-editor-'+width);await close();
      await click(control('Eliminar tarea'));await wait('document.querySelector("mat-dialog-container textarea")');await inspect('task-cancellation-'+width);await close();
      await navigate('/tareas/'+identity(40),'document.querySelector(".progress-line progress")');await inspect('task-detail-'+width);
      await click(control('Eliminar subtarea'));await wait('document.querySelector("mat-dialog-container textarea")');await inspect('subtask-cancellation-'+width);
      await evaluate('(()=>{const field=document.querySelector("mat-dialog-container textarea");field.value="Anulacion sintetica para recalculo RN03";field.dispatchEvent(new Event("input",{bubbles:true}));})()');
      await click(button('Confirmar anulacion'));await wait('!document.querySelector("mat-dialog-container") && document.querySelector(".progress-line progress")?.value===50');await inspect('subtask-progress-50-'+width);
      await navigate('/administracion/colaboracion',control('Desactivar campo'));await inspect('fields-actions-'+width);
      await click(control('Desactivar campo'));await wait('document.querySelector("mat-dialog-container textarea")');await inspect('field-deactivation-'+width);await close();
      for(const [label,action] of [['Etiquetas','Archivar etiqueta'],['Plantillas','Desactivar plantilla'],['Recurrencia','Desactivar programacion']]){
        await click(tab(label));await wait(control(action));await inspect(action.toLowerCase().replaceAll(' ','-')+'-'+width);
        await click(control(action));await wait('document.querySelector("mat-dialog-container textarea")');await inspect(action.toLowerCase().replaceAll(' ','-')+'-dialog-'+width);await close();
      }
      await navigate('/administracion/configuracion','document.body.innerText.includes("Jornadas y festivos")');await click(tab('Calendarios'));
      await click(control('Festivos'));await wait(control('Archivar festivo'));await inspect('holiday-actions-'+width);
      await click(control('Archivar festivo'));await wait('document.querySelector("mat-dialog-container input[type=password]")');await inspect('holiday-archive-'+width);await close();
      role='colaborador';f13Cancelled=false;await navigate('/tareas/'+identity(40),'document.body.innerText.includes("Crear subtarea")');
      if(await evaluate('!!'+button('Eliminar')))throw Error('Collaborator task cancellation exposed');
      await inspect('collaborator-own-subtasks-'+width);await click(button('Crear subtarea'));await wait('document.querySelector("mat-dialog-container input")');await inspect('collaborator-create-subtask-'+width);await close();
    }`});
  ts.forEachChild(node, visit);
}
visit(tree);
if (replacements.length !== 2) throw Error('Unexpected immutable visual driver structure');
for (const replacement of replacements.sort((first,second)=>second.start-first.start))
  source = source.slice(0,replacement.start)+replacement.text+source.slice(replacement.end);
source = source.replaceAll('ocote-f12-', 'ocote-f13-').replaceAll('localhost:8445','localhost:8475')
  .replace('server.listen(8445,','server.listen(8475,');
source = source.replace('await evaluate(`Promise.all([...document.images].map(image=>image.decode()))`);',
  "await wait('[...document.images].filter(image=>image.checkVisibility()).every(image=>image.complete && image.naturalWidth>0)');");
const runner = new Module(original, module);
runner.filename = original;
runner.paths = Module._nodeModulePaths(path.dirname(original));
runner._compile(source, original);