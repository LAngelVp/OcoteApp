import { HttpErrorResponse } from '@angular/common/http';
import { TestBed } from '@angular/core/testing';
import { codeLabel, fieldLabel, reference } from './presentation';
import { commandMessage, problem } from '../core/problem';
import { RecordDetails } from './record-details';
import { IntegrationsPage } from '../admin/integrations.page';

describe('Spanish presentation without changing technical references', () => {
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

  it('keeps identifiers in secondary details, with the supplied actor name in general information', () => {
    TestBed.configureTestingModule({ imports:[RecordDetails] });
    const fixture = TestBed.createComponent(RecordDetails);
    fixture.componentRef.setInput('record',{ actor_id:'018f9300-6251-7000-8000-000000000001',actor_name:'Ana Lopez',event_type:'stage_changed' });
    fixture.detectChanges();
    const support = fixture.nativeElement.querySelector('.support-section') as HTMLElement;
    expect(support.textContent).toContain('018f9300');
    const general = fixture.nativeElement.querySelector('.record-section:not(.support-section)') as HTMLElement;
    expect(general.textContent).toContain('Ana Lopez');
    expect(general.textContent).toContain('Cambio de etapa');
    expect(general.textContent).not.toContain('018f9300');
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