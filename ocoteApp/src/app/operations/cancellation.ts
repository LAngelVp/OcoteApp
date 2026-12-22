import { inject, Injectable } from '@angular/core';
import { MatDialog } from '@angular/material/dialog';
import { firstValueFrom } from 'rxjs';
import { Api, Row, text, version } from '../core/api';
import { Session } from '../core/session';
import { Editor, reason } from '../shared/editor';

export type CancelKind = 'plan' | 'objective' | 'task' | 'subtask';
export function canCancel(session: Session, kind: CancelKind, row: Row, parent?: Row): boolean {
  if (row['cancelled_at'] || row['completed_at'] || row['status'] === 'closed'
      || parent?.['completed_at'] || parent?.['cancelled_at']) return false;
  const user = session.user();
  if (!user) return false;
  if (kind === 'plan' || kind === 'objective') return ['admin', 'gerente'].includes(user.role);
  return ['admin', 'lider'].includes(user.role) || kind === 'subtask'
    && user.role === 'colaborador' && parent?.['assignee_id'] === user.id;
}

@Injectable({providedIn:'root'})
export class Cancellation {
  private readonly api = inject(Api);
  private readonly dialog = inject(MatDialog);
  private readonly session = inject(Session);
  async open(kind: CancelKind, row: Row, parent?: Row): Promise<boolean | 'reload'> {
    if (!canCancel(this.session, kind, row, parent)) return false;
    const name = {plan:'plan',objective:'objetivo',task:'tarea',subtask:'subtarea'}[kind];
    const path = {plan:'/annual-plans/',objective:'/objectives/',task:'/tasks/',subtask:'/subtasks/'}[kind];
    const result = await firstValueFrom(this.dialog.open(Editor, {width:'560px',maxWidth:'96vw',data:{
      title:'Eliminar ' + name, confirm:'Confirmar anulacion',
      message:'Se anulara "' + text(row,'title') + '" y dejara de aparecer en las vistas activas. Los datos originales y la trazabilidad se conservan. Esta accion no borra archivos ni historial.',
      fields:[reason()], submit:(values:Row) => this.api.command(path + text(row,'id') + '/cancellation',{
        ...values,expected_version:version(row),...(parent ? {expected_task_version:version(parent)} : {}),
      }),
    }}).afterClosed());
    return result === 'reload' ? 'reload' : result === true;
  }
}