import { TestBed } from '@angular/core/testing';
import { Row } from '../core/api';
import { RecordDetails } from './record-details';

describe('Read-only structured record details', () => {
  const setup = async (record: Row, summary = false) => {
    await TestBed.configureTestingModule({ imports: [RecordDetails] }).compileComponents();
    const fixture = TestBed.createComponent(RecordDetails);
    fixture.componentRef.setInput('record', record); fixture.componentRef.setInput('summary', summary);
    fixture.detectChanges(); return fixture;
  };
  it('renders Spanish labels, flags, roles and zero without raw JSON or changing the input', async () => {
    const row = Object.freeze({ name:'Initial',code:'open',position:0,is_active:true,is_initial:true,requires_evidence:false,allowed_roles:['admin','lider'] });
    const fixture = await setup(row,true), content = fixture.nativeElement.textContent as string;
    expect(content).toContain('Initial'); expect(content).toContain('Informaci\u00f3n general');
    expect(content).toContain('Activo'); expect(content).toContain('Inicial'); expect(content).toContain('No');
    expect(content).toContain('Administrador'); expect(content).toContain('L\u00edder'); expect(content).toContain('0');
    expect(fixture.nativeElement.querySelectorAll('pre').length).toBe(0);
    expect(fixture.nativeElement.querySelectorAll('.badge').length).toBeGreaterThan(3);
    expect(content).not.toContain('is_active'); expect(row.position).toBe(0);
  });
  it('formats instants in Mexico City and keeps civil dates on their original day', async () => {
    const fixture = await setup({ created_at:'2026-11-25T02:00:00Z',due_date:'2028-02-29',updated_at:'invalid' });
    const content = fixture.nativeElement.textContent as string;
    const expected = new Intl.DateTimeFormat('es-MX',{dateStyle:'medium',timeStyle:'short',timeZone:'America/Mexico_City'}).format(new Date('2026-11-25T02:00:00Z'));
    expect(content).toContain(expected); expect(content).toContain('29 de febrero de 2028');
    expect(content).toContain('Fecha no disponible'); expect(fixture.nativeElement.querySelector('time[datetime="2026-11-25T02:00:00Z"]')?.dateTime).toBe('2026-11-25T02:00:00Z');
  });
  it('resolves names in both history snapshots while preserving their own identifier', async () => {
    const identity = '00000000-0000-4000-8000-000000000001';
    const snapshot = Object.freeze({ id:identity, stage_id:'stage-id',stage_name:'Por Hacer',
      assignee_id:'person-id',assignee_name:'Ana Lopez',objective_id:'objective-id',objective_title:'Mejorar servicio',
      priority_id:'priority-id',priority_name:'Alta',uploaded_by:'uploader-id',uploaded_by_name:'Luis Vallejo' });
    const fixture = await setup({ before_data:snapshot,after_data:{...snapshot,stage_name:'Completado'} });
    const content = fixture.nativeElement.textContent as string;
    for (const name of ['Por Hacer','Completado','Ana Lopez','Mejorar servicio','Alta','Luis Vallejo',identity]) expect(content).toContain(name);
    for (const id of ['stage-id','person-id','objective-id','priority-id','uploader-id']) expect(content).not.toContain(id);
    expect(snapshot.stage_id).toBe('stage-id');
    expect(content).toContain('Identificador');
  });
  it('never substitutes an unavailable authorized reference with its raw UUID', async () => {
    const identity = '00000000-0000-4000-8000-000000000002';
    const fixture = await setup({stage_id:identity,actor_id:identity,objective_id:identity,priority_id:identity});
    expect(fixture.nativeElement.textContent).toContain('Nombre no disponible en este registro');
    expect(fixture.nativeElement.textContent).not.toContain(identity);
  });
  it('resolves nested evidence and option lists with separate missing-name fallbacks', async () => {
    const snapshot = Object.freeze({ evidence_ids:['file-one','file-two'],evidence_names:['informe.pdf',null],
      stage_rules:{id:'stage-support',name:'Finalizada',kind:'completed',requires_evidence:true},
      metadata:[{definition_id:'field-id',definition_name:'Validacion',option_ids:['option-id'],option_names:['Revisado']}],
      created_by:'creator-id',created_by_name:'Ana Lopez',uploaded_by:'uploader-id',uploaded_by_name:'Luis Vallejo' });
    const fixture = await setup({after_data:snapshot}), content = fixture.nativeElement.textContent as string;
    for (const name of ['informe.pdf','Finalizada','Reglas de etapa','Validacion','Revisado','Ana Lopez','Luis Vallejo','Identificador para soporte']) expect(content).toContain(name);
    expect(content).toContain('Nombre no disponible en este registro');
    for (const id of ['file-one','file-two','field-id','option-id','creator-id','uploader-id']) expect(content).not.toContain(id);
    expect(content).not.toContain('Dato adicional'); expect(content).not.toContain('[object Object]');
    const headings = Array.from(fixture.nativeElement.querySelectorAll('h4') as NodeListOf<HTMLElement>).map(heading => heading.textContent);
    const general = headings.findIndex(heading => heading?.endsWith('Reglas de etapa'));
    const support = headings.findIndex(heading => heading?.endsWith('Reglas de etapa / Datos para soporte'));
    expect(general).toBeGreaterThan(-1);expect(support).toBeGreaterThan(general);
    expect(snapshot.evidence_ids).toEqual(['file-one','file-two']);
  });
  it('does not leak unknown UUID values outside identified support fields', async () => {
    const identity = '00000000-0000-4000-8000-000000000003';
    const fixture = await setup({stage_code:'custom-stage',stage_name:'Por revisar',extra_reference:identity});
    expect(fixture.nativeElement.textContent).toContain('Por revisar');
    expect(fixture.nativeElement.textContent).toContain('Referencia sin nombre disponible');
    expect(fixture.nativeElement.textContent).not.toContain(identity);
    expect(fixture.nativeElement.textContent).not.toContain('custom-stage');
  });
  it('shows nested audit snapshots and object lists as sections, never object coercion', async () => {
    const fixture = await setup({ before_data:{ is_active:false,department_id:null },after_data:{ is_active:true,reason:'Current reason' },evidence:[{ name:'Attachment',id:'file-id' }] });
    const content = fixture.nativeElement.textContent as string;
    expect(content).toContain('Estado anterior'); expect(content).toContain('Estado posterior');
    expect(content).toContain('Inactivo'); expect(content).toContain('Current reason'); expect(content).toContain('Attachment');
    expect(content).not.toContain('[object Object]'); expect(content).not.toContain('{');
  });
  it('separates readable audit snapshots and service actors from original support references', async () => {
    const identity = '00000000-0000-4000-8000-000000000004';
    const row = Object.freeze({ id:identity,event_type:'service_authenticated',entity_type:'api_keys',entity_id:identity,entity_name:'Entrega de avisos',actor_kind:'service',actor_id:null,actor_service_id:identity,actor_service_name:'Avisos del equipo',outcome:'success',after_data:Object.freeze({command:'evidence_download_requested',task_id:identity,task_name:'Revisar informe',changed_keys:['risk_accepted'],enabled:false}) });
    const fixture = await setup(row,true);
    fixture.componentRef.setInput('audit',true); fixture.detectChanges();
    const general = Array.from(fixture.nativeElement.querySelectorAll('.record-section:not(.support-section)') as NodeListOf<HTMLElement>).map(section => section.textContent).join(' ');
    for (const expected of ['Cuenta de servicio autenticada','Claves de servicio','Entrega de avisos','Avisos del equipo','No corresponde a este evento','Descarga de evidencia solicitada','Revisar informe','Riesgo aceptado','No']) expect(general).toContain(expected);
    for (const original of [identity,'service_authenticated','api_keys','evidence_download_requested','risk_accepted']) expect(general).not.toContain(original);
    const support = Array.from(fixture.nativeElement.querySelectorAll('.support-section') as NodeListOf<HTMLElement>).map(section => section.textContent).join(' ');
    for (const original of [identity,'service_authenticated','api_keys','evidence_download_requested','risk_accepted']) expect(support).toContain(original);
    expect(fixture.nativeElement.querySelector('h3')?.textContent).toBe('Cuenta de servicio autenticada');
    const sections = Array.from(fixture.nativeElement.querySelectorAll('.record-section') as NodeListOf<HTMLElement>);
    const firstSupport = sections.findIndex(section => section.classList.contains('support-section'));
    expect(firstSupport).toBeGreaterThan(0);
    expect(sections.slice(firstSupport).every(section => section.classList.contains('support-section'))).toBeTrue();
    expect(sections[firstSupport].querySelector('h4')?.textContent).toBe('Datos para soporte');
    expect(row.after_data.task_id).toBe(identity);
  });
  it('handles nulls, missing values and empty collections without dropping false or zero', async () => {
    const fixture = await setup({ name:null,description:'',allowed_roles:[],before_data:{},position:0,is_active:false });
    const content = fixture.nativeElement.textContent as string;
    expect(content).toContain('Sin informaci\u00f3n'); expect(content).toContain('Sin elementos');
    expect(content).toContain('Inactivo'); expect(content).toContain('0');
    fixture.componentRef.setInput('record',{}); fixture.detectChanges();
    expect(fixture.nativeElement.textContent).toContain('Sin informaci\u00f3n registrada.');
  });
  it('escapes user content and omits secret fields even in nested snapshots', async () => {
    const fixture = await setup({ name:'<img src=x onerror=alert(1)>',password_hash:'PRIVATE',after_data:{ access_token:'PRIVATE',name:'Allowed' } });
    expect(fixture.nativeElement.textContent).toContain('<img src=x onerror=alert(1)>');
    expect(fixture.nativeElement.querySelector('img')).toBeNull();
    expect(fixture.nativeElement.textContent).not.toContain('PRIVATE'); expect(fixture.nativeElement.textContent).toContain('Allowed');
  });
  it('refreshes every section when another record is displayed', async () => {
    const fixture = await setup({ name:'Previous',is_active:true },true);
    fixture.componentRef.setInput('record',{ key:'organization_timezone',value:'America/Mexico_City',version:2 }); fixture.detectChanges();
    expect(fixture.nativeElement.textContent).not.toContain('Previous');
    expect(fixture.nativeElement.textContent).toContain('Zona horaria'); expect(fixture.nativeElement.textContent).toContain('America/Mexico_City');
  });
  it('preserves codes and free text even when they match an enum and puts general information first', async () => {
    const fixture = await setup({ id:'record-id',version:1,name:'admin',code:'open',value:'custom',reason:'active' },true);
    expect(fixture.nativeElement.querySelector('h3')?.textContent).toBe('admin');
    const definitions = Array.from(fixture.nativeElement.querySelectorAll('.record-field') as NodeListOf<HTMLElement>);
    expect(definitions.find(field => field.querySelector('dt')?.textContent === 'C\u00f3digo')?.querySelector('dd')?.textContent?.trim()).toBe('open');
    expect(definitions.find(field => field.querySelector('dt')?.textContent === 'Valor')?.querySelector('dd')?.textContent?.trim()).toBe('custom');
    expect(fixture.nativeElement.querySelector('h4')?.textContent).toBe('Informaci\u00f3n general');
  });
});