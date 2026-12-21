import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { Api, Row } from '../core/api';
import { Problem, problem } from '../core/problem';
import { Feedback } from '../shared/feedback';

@Component({
  changeDetection:ChangeDetectionStrategy.OnPush,
  imports:[MatDialogModule,MatButtonModule,MatIconModule,Feedback],
  template:`<h2 mat-dialog-title>{{data.evidence ? 'Reemplazar evidencia' : 'Cargar evidencia'}}</h2><mat-dialog-content>
    <ocote-feedback [issue]="issue()" /><p>{{data.validationLabel}}</p><label>Archivo PDF, PNG o JPEG<input type="file" accept="application/pdf,image/png,image/jpeg" [disabled]="busy() || !!issue()?.conflict" (change)="choose($event)"></label>
    @if (data.evidence) { <label>Motivo del reemplazo<textarea maxlength="2000" [disabled]="busy()" (input)="reason.set($any($event.target).value)"></textarea></label> }
    @if (invalid()) { <p class="problem" role="alert">{{invalid()}}</p> }</mat-dialog-content>
    <mat-dialog-actions><button mat-button type="button" [mat-dialog-close]="undefined" [disabled]="busy()">Cancelar</button><button mat-flat-button type="button" [disabled]="busy() || !file() || !!issue()?.conflict || !!data.evidence && reason().trim().length < 10" (click)="upload()"><mat-icon>upload_file</mat-icon>Cargar evidencia</button></mat-dialog-actions>`,
  styles:[`label,input,textarea{display:block;max-width:100%;margin:8px 0}textarea{width:100%;min-height:80px;color:var(--ocote-text);background:var(--ocote-surface)}`],
})
export class EvidenceUpload {
  readonly data = inject<{task:Row;limit:number;validationLabel:string;evidence?:Row}>(MAT_DIALOG_DATA);
  private readonly api = inject(Api);
  private readonly ref = inject(MatDialogRef<EvidenceUpload>);
  readonly file = signal<File | null>(null);
  readonly busy = signal(false);
  readonly invalid = signal('');
  readonly reason = signal('');
  readonly issue = signal<Problem | null>(null);
  choose(event: Event): void {
    const input = event.target as HTMLInputElement, file = input.files?.[0];
    this.file.set(null); this.invalid.set('');
    const patterns: Record<string,RegExp> = {'application/pdf':/\.pdf$/i,'image/png':/\.png$/i,'image/jpeg':/\.jpe?g$/i};
    if (!file) return;
    if (!file.size || file.size > this.data.limit || !patterns[file.type]?.test(file.name)) {
      this.invalid.set('Archivo vacio, demasiado grande o tipo/extension no permitido.'); input.value=''; return;
    }
    this.file.set(file);
  }
  async upload(): Promise<void> {
    const file = this.file();
    if (!file || this.busy() || this.issue()?.conflict) return;
    this.busy.set(true); this.ref.disableClose=true;
    try {
      const result = this.data.evidence
        ? await this.api.replaceEvidence(this.data.task,this.data.evidence,file,this.reason().trim())
        : await this.api.upload(this.data.task,file);
      this.ref.close(result);
    } catch(error) { this.issue.set(problem(error)); }
    finally { this.busy.set(false); this.ref.disableClose=false; }
  }
}