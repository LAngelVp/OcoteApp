import { inject, Injectable } from '@angular/core';
import { MatDialog } from '@angular/material/dialog';
import { firstValueFrom } from 'rxjs';
import { Api, Page, Row, text, version } from '../core/api';
import { Editor, EditorAction, Field, options, reason } from '../shared/editor';
import { Session } from '../core/session';
import { EvidenceFormat, EvidenceUpload } from './evidence-upload';

@Injectable({ providedIn: 'root' })
export class Transition {
  private readonly api = inject(Api);
  private readonly dialog = inject(MatDialog);
  private readonly session = inject(Session);
  async open(row: Row, destination = ''): Promise<boolean | 'reload' | undefined> {
    const workflow = await this.api.get<{ stages: Row[]; transitions: Row[] }>('/catalogs/workflow');
    const destinations = new Set(workflow.transitions.filter(edge => edge['from_stage_id'] === row['stage_id']).map(edge => edge['to_stage_id']));
    const stages = workflow.stages.filter(stage => stage['is_active'] !== false && destinations.has(stage['id']));
    let target = stages.find(stage => stage['id'] === destination);
    if (destination && !target) throw new Error('Transition unavailable');
    if (!target) {
      const selected = await firstValueFrom(this.dialog.open(Editor, { width: '560px', maxWidth: '96vw', data: {
        title: 'Seleccionar etapa', confirm: 'Continuar', fields: [{ key: 'to_stage_id', label: 'Etapa destino', type: 'select', required: true, options: options(stages) }],
        submit: async (values: Row) => { target = stages.find(stage => stage['id'] === values['to_stage_id']); },
      } }).afterClosed());
      if (selected !== true || !target) return;
    }
    const fields: Field[] = target['requires_reason'] ? [reason()] : [];
    const actions: EditorAction[] = [];
    let current = row;
    let message = 'La tarea "' + text(row, 'title') + '" pasara a "' + text(target, 'name') + '".';
    const evidenceRequired = !!(target['requires_evidence'] || (row['requires_evidence'] && target['kind'] === 'completed'));
    if (evidenceRequired) {
      const path = '/tasks/' + text(row, 'id') + '/evidence';
      const page = await this.api.get<Page & { uploads_configured: boolean; upload_limit_bytes:number; validation_label?:string; allowed_types?:EvidenceFormat[]; accept?:string }>(path, { limit: '5' });
      const files = page.next_cursor ? [...page.items, ...await this.api.all(path, { cursor: page.next_cursor })] : page.items;
      const selection: Field = { key: 'evidence_ids', label: 'Evidencias adjuntas a la tarea', type: 'multi', required: true, options: options(files, 'original_name'),
        hint: files.length ? 'Archivos previamente adjuntos y verificados de esta tarea.' : 'No hay evidencias adjuntas disponibles para seleccionar.' };
      fields.push(selection);
      if (page.uploads_configured && page.allowed_types?.length && page.accept && this.session.has('tasks:transition') && !row['completed_at']) {
        actions.push({label:'Cargar nueva evidencia',icon:'upload_file',run:async () => {
          const result = await firstValueFrom(this.dialog.open(EvidenceUpload,{width:'560px',maxWidth:'96vw',data:{task:current,limit:page.upload_limit_bytes,formats:page.allowed_types,accept:page.accept,validationLabel:page.validation_label ?? 'Validacion configurada'}}).afterClosed());
          if (!result) return;
          const saved = result['evidence'] as Row;
          current = result['task'] as Row;
          selection.options = [...selection.options ?? [],...options([saved],'original_name')];
          return {evidence_ids:[text(saved,'id')]};
        }});
      }
      if (!files.length) message += ' No hay evidencias verificadas adjuntas a esta tarea. Adjunta un archivo desde el detalle de la tarea antes de continuar.';
      if (page.uploads_configured === false) message += ' Las cargas no estan habilitadas: falta configurar el almacenamiento privado y/o la validacion de archivos. Contacta al operador; no se puede omitir el requisito de evidencia.';
    }
    return firstValueFrom(this.dialog.open(Editor, { width: '640px', maxWidth: '96vw', data: {
      title: 'Cambiar a ' + text(target, 'name'), fields, actions,
      evidenceLink:evidenceRequired ? '/tareas/' + encodeURIComponent(text(row,'id')) : undefined,
      message,
      submit: (values: Row) => this.api.command('/tasks/' + text(row, 'id') + '/stage-transitions', {
        ...values, expected_version: version(current), to_stage_id: target!['id'],
      }),
    } }).afterClosed());
  }
}