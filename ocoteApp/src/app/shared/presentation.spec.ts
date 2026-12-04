import { HttpErrorResponse } from '@angular/common/http';
import { TestBed } from '@angular/core/testing';
import { auditActor, auditPresentation, codeLabel, fieldLabel, reference } from './presentation';
import { commandMessage, problem } from '../core/problem';
import { RecordDetails } from './record-details';
import { IntegrationsPage } from '../admin/integrations.page';

describe('Spanish presentation without changing technical references', () => {
  it('translates the 35 official audit events and distinguishes actors without inventing names', () => {
    const events = ['bootstrap_admin','login_success','login_failed','session_refreshed','refresh_reuse','logout','password_changed','administration_changed','security_denied','export_requested','export_prepared','export_failed','export_denied','service_authenticated','federation_started','federation_verified','federation_failed','federation_consumed','external_identity_provisioned','external_identity_revoked','external_identity_bound','external_identity_authenticated','f12_job_created','f12_job_updated','import_created','import_previewed','import_committed','import_expired','executive_report_created','executive_report_downloaded','executive_report_failed','operation_requested','operation_completed','retention_policy_changed','operations_agent_changed'];
    expect(events.length).toBe(35);
    for (const event of events) expect(auditPresentation('event_type',event)).not.toMatch(/Sin clasificar|no reconocido/);
    expect(auditActor({actor_id:'person',actor_name:'Ana Lopez',actor_kind:'human'})).toBe('Ana Lopez');
    expect(auditActor({actor_id:null,actor_service_id:'service',actor_service_name:'Repeticion',actor_kind:'service'})).toBe('Repeticion');
    expect(auditActor({actor_id:null,actor_kind:'anonymous'})).toBe('Sin identificar');
    expect(auditActor({actor_id:'person'})).toBe('Persona no disponible');
    expect(auditPresentation('event_type','unknown_event')).toBe('Evento no reconocido');
    expect(auditPresentation('command','unknown_command')).toBe('Operacion no reconocida');
    expect(auditPresentation('changed_keys','risk_accepted')).toBe('Riesgo aceptado');
  });
  it('covers provider, module, permission, event, entity and delivery dictionaries', () => {
    for (const code of ['local_storage','azure_blob','sso','tasks:read','dependency_changed','critical','task','dead_letter','VERIFIED']) {
      expect(codeLabel(code)).not.toBe(code);
      expect(codeLabel(code)).not.toBe('Sin clasificar');
    }
    expect(fieldLabel('root')).toBe('Carpeta privada');
    expect(fieldLabel('primary-dark')).toBe('Color principal oscuro');
    expect(fieldLabel('on-primary')).toBe('Texto sobre el color principal');
  });

  it('uses only supplied names and preserves immutable UUIDs for links and commands', () => {
    const identity = '018f9300-6251-7000-8000-000000000001';
    const row = Object.freeze({ actor_id:identity,actor_name:'Ana Lopez' });
    expect(reference(row,'actor_id')).toBe('Ana Lopez');
    expect(row.actor_id).toBe(identity);
    expect(reference({ actor_id:identity,actor_name:identity },'actor_id')).toBe('Nombre no disponible');
    expect(reference({ actor_id:identity },'actor_id')).toBe('Nombre no disponible');
    expect(reference({ predecessor_task_id:identity,predecessor_task_title:'Revisar propuesta' },'predecessor_task_id')).toBe('Revisar propuesta');
  });

  it('keeps record identifiers in support and replaces actor references with supplied names', () => {
    TestBed.configureTestingModule({ imports:[RecordDetails] });
    const fixture = TestBed.createComponent(RecordDetails);
    const row = Object.freeze({id:'support-record',request_id:'support-request',actor_id:'018f9300-6251-7000-8000-000000000001',actor_name:'Ana Lopez',event_type:'stage_changed'});
    fixture.componentRef.setInput('record',row);
    fixture.detectChanges();
    const support = fixture.nativeElement.querySelector('.support-section') as HTMLElement;
    expect(support.textContent).toContain('support-record');expect(support.textContent).toContain('support-request');
    expect(support.textContent).not.toContain(row.actor_id);
    const general = fixture.nativeElement.querySelector('.record-section:not(.support-section)') as HTMLElement;
    expect(general.textContent).toContain('Ana Lopez');
    expect(general.textContent).toContain('Cambio de etapa');
    expect(general.textContent).not.toContain('018f9300');
    expect(row.actor_id).toBe('018f9300-6251-7000-8000-000000000001');
  });

  it('shows a connector name as the delivery title, not a delivery or subscription UUID', () => {
    const page = { current:() => 'webhook-deliveries' } as unknown as IntegrationsPage;
    const row = { id:'technical-delivery',subscription_id:'technical-subscription',subscription_name:'Avisos del equipo' };
    expect(IntegrationsPage.prototype.rowTitle.call(page,row)).toBe('Entrega de aviso · Avisos del equipo');
    expect(row.subscription_id).toBe('technical-subscription');
  });

  it('provides safe messages for pending error families without leaking unknown error bodies', () => {
    for (const code of ['EVIDENCE_STORAGE_MIGRATION_REQUIRED','DEPENDENCY_CYCLE','SSO_JIT_MAPPING_INVALID','WEBHOOK_CURRENT_SCOPE_DENIED','IMPORT_METADATA_INVALID','VAULT_UNAVAILABLE']) {
      expect(commandMessage(code)).toBeTruthy();
      expect(commandMessage(code)).not.toContain(code);
    }
    const issue = problem(new HttpErrorResponse({ status:422,error:{ code:'UNRECOGNIZED_INTERNAL_SQL',detail:'PRIVATE-SQL',errors:[{input:'PASSWORD'}] } }));
    expect(JSON.stringify(issue)).not.toContain('SQL');
    expect(JSON.stringify(issue)).not.toContain('PASSWORD');
    expect(codeLabel('UNRECOGNIZED_INTERNAL_SQL')).toBe('Sin clasificar');
  });
});