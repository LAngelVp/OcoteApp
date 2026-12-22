import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MAT_DIALOG_DATA, MatDialogModule } from '@angular/material/dialog';
import { MatIconModule } from '@angular/material/icon';
import { Row } from '../core/api';
import { instant, label } from '../shared/presentation';
import { RichText } from '../shared/rich-text';

export interface SubtaskDetailData { child: Row; taskTitle: string; editable: boolean; }

@Component({
  changeDetection: ChangeDetectionStrategy.OnPush,
  imports: [MatDialogModule, MatButtonModule, MatIconModule, RichText],
  template: `<h2 mat-dialog-title>{{ child['title'] }}</h2>
    <mat-dialog-content>
      <p class="muted">Subtarea de {{ data.taskTitle }}</p>
      <dl class="facts">
        <div><dt>Estado</dt><dd><span class="status">{{ label(child['status']) }}</span></dd></div>
        <div><dt>Puntualidad vigente</dt><dd><span class="status" [class.bad]="child['is_overdue'] || child['punctuality_status'] === 'late'">{{ label(child['punctuality_status']) }}</span></dd></div>
        <div><dt>Puntualidad original</dt><dd><span class="status">{{ label(child['baseline_punctuality_status']) }}</span></dd></div>
        <div><dt>Inicio</dt><dd>{{ child['start_date'] }}</dd></div>
        <div><dt>Compromiso original</dt><dd>{{ child['original_due_date'] }}</dd></div>
        <div><dt>Compromiso vigente</dt><dd>{{ child['due_date'] }}</dd></div>
        @if (child['completed_at']) { <div><dt>Cierre real</dt><dd>{{ instant(child['completed_at']) }}</dd></div> }
        <div><dt>Versión</dt><dd>{{ child['version'] }}</dd></div>
      </dl>
      <section aria-label="Detalle y pasos" class="steps"><h3>Detalle y pasos</h3>
        <ocote-rich-text [value]="child['description']" emptyLabel="Sin detalle registrado." />
      </section>
      <details class="trace"><summary>Fechas y referencias de soporte</summary><dl class="facts">
        <div><dt>Identificador de subtarea</dt><dd>{{ child['id'] }}</dd></div>
        <div><dt>Identificador de tarea</dt><dd>{{ child['task_id'] }}</dd></div>
        <div><dt>Creada por</dt><dd>{{ child['created_by_name'] || child['created_by'] }}</dd></div>
        <div><dt>Creación</dt><dd>{{ instant(child['created_at']) }}</dd></div>
        <div><dt>Última actualización</dt><dd>{{ instant(child['updated_at']) }}</dd></div>
        <div><dt>Cambio de compromiso (días)</dt><dd>{{ child['due_date_delta_days'] }}</dd></div>
        <div><dt>Retraso original (días)</dt><dd>{{ child['baseline_delay_days'] }}</dd></div>
        <div><dt>Retraso vigente (días)</dt><dd>{{ child['delay_days'] }}</dd></div>
        @if (child['cancelled_at']) {
          <div><dt>Anulación</dt><dd>{{ instant(child['cancelled_at']) }}</dd></div>
          <div><dt>Anulada por</dt><dd>{{ child['cancelled_by_name'] || child['cancelled_by'] }}</dd></div>
          <div><dt>Motivo</dt><dd>{{ child['cancel_reason'] }}</dd></div>
        }
      </dl></details>
    </mat-dialog-content>
    <mat-dialog-actions align="end">
      <button mat-button mat-dialog-close>Cerrar</button>
      @if (data.editable) { <button mat-flat-button mat-dialog-close="edit"><mat-icon>edit</mat-icon>Editar</button> }
    </mat-dialog-actions>`,
  styles: [`:host {display:block; min-width:0; overflow-wrap:anywhere;}
    .facts {grid-template-columns:repeat(auto-fit,minmax(min(100%,10rem),1fr));}
    .steps {width:100%; min-width:0; padding-block:16px; border-top:1px solid var(--ocote-border);}
    .steps h3 {margin:0 0 12px; color:var(--ocote-secondary);}
    .trace {color:var(--ocote-text); padding-top:12px; border-top:1px solid var(--ocote-border);}
    .trace summary {cursor:pointer;} .trace .facts {margin-top:16px;}`],
})
export class SubtaskDetail {
  readonly data = inject<SubtaskDetailData>(MAT_DIALOG_DATA);
  readonly child = this.data.child;
  readonly label = label;
  readonly instant = instant;
}