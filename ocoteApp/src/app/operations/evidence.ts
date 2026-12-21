import { ChangeDetectionStrategy as OcoteChangeDetection } from '@angular/core';
import { Component, inject, input, OnInit, output, signal } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import { MatDialog } from '@angular/material/dialog';
import { firstValueFrom } from 'rxjs';
import { Api, Page, Row, text, version } from '../core/api';
import { Session } from '../core/session';
import { problem, Problem } from '../core/problem';
import { Feedback } from '../shared/feedback';
import { instant, reference } from '../shared/presentation';
import { Editor, reason } from '../shared/editor';
import { EvidenceFormat, evidenceFileAllowed, evidenceHelp, EvidenceUpload } from './evidence-upload';

@Component({
  changeDetection: OcoteChangeDetection.OnPush,
    selector: 'ocote-evidence',
    imports: [MatButtonModule, MatIconModule, MatTooltipModule, Feedback],
    template: `<section class="detail-section" id="evidencias"><header class="page-heading"><h2>Evidencias</h2><div class="actions">@if (canChange() && configured()) { <button mat-stroked-button [disabled]="busy() || !!issue()?.conflict" (click)="openUpload()"><mat-icon>upload_file</mat-icon>Cargar evidencia</button> }<button mat-icon-button aria-label="Recargar evidencias" matTooltip="Recargar" [disabled]="busy()" (click)="load()"><mat-icon>refresh</mat-icon></button></div></header>
    <ocote-feedback [issue]="issue()" />@if (busy()) { <p role="status">Procesando archivo...</p> }
    @if (configured()) { <p class="notice" role="status">{{ validationLabel() }}</p> }
    @if (session.has('tasks:transition') && !task()['completed_at']) {
      @if (configured()) { <p>{{help()}}</p><div class="toolbar"><label>Archivo de evidencia<input #picker type="file" [attr.accept]="accept()" [disabled]="busy() || !!issue()?.conflict" (change)="choose($event)"></label>
        <button mat-stroked-button [disabled]="!file() || busy() || !!issue()?.conflict" (click)="upload()"><mat-icon>upload_file</mat-icon>Adjuntar</button></div> }
      @else { <p class="notice" role="status">Almacenamiento y validacion de archivos pendientes de configuracion del operador.</p> }
      @if (invalid()) { <p role="alert">{{ invalid() }}</p> }
      @if (issue()?.conflict) { <button mat-stroked-button [disabled]="busy()" (click)="discard()">Descartar archivo y recargar tarea</button> }
    }
    @if (!rows().length && !busy()) { <p class="muted">Sin evidencias.</p> }
    @for (row of rows(); track row['id']) { <div class="evidence-row"><div><strong>{{ row['original_name'] }}</strong><p>{{row['description']}}</p><small>{{ row['size_bytes'] }} bytes · {{ instant(row['created_at']) }} · Adjuntado por {{ reference(row, 'uploaded_by') }}</small><details><summary>Datos para soporte</summary><small>Referencia del autor: {{ row['uploaded_by'] }}</small><small class="digest">SHA-256 {{ row['sha256'] }}</small></details><small>{{ row['validation_label'] || 'Validacion no informada' }}</small></div><div class="actions"><button mat-icon-button aria-label="Descargar evidencia" matTooltip="Descargar adjunto" [disabled]="busy()" (click)="download(row)"><mat-icon>download</mat-icon></button>@if (canChange()) { <button mat-button [disabled]="busy() || !!issue()?.conflict" (click)="modify(row)"><mat-icon>edit</mat-icon>Modificar</button><button mat-button [disabled]="busy() || !!issue()?.conflict" (click)="remove(row)"><mat-icon>delete_outline</mat-icon>Eliminar</button> }</div></div> }
    @if (next()) { <button mat-stroked-button [disabled]="busy()" (click)="load(next()!)">Mas evidencias</button> }
  </section>`,
    styles: [`.evidence-row { display:flex; align-items:center; justify-content:space-between; gap:1rem; padding:1rem 4px; border-bottom:1px solid var(--ocote-border); } .evidence-row div { min-width:0; overflow-wrap:anywhere; } small { display:block; } input { display:block; max-width:100%; margin-top:.5rem; } .digest { font-family:monospace; font-size:.75rem; }`]
})
export class Evidence implements OnInit {
  readonly reference = reference;
  readonly task = input.required<Row>();
  readonly refresh = output<void>();
  readonly session = inject(Session);
  private readonly api = inject(Api);
  private readonly dialog = inject(MatDialog);
  readonly rows = signal<Row[]>([]);
  readonly next = signal<string | null>(null);
  readonly issue = signal<Problem | null>(null);
  readonly invalid = signal('');
  readonly busy = signal(false);
  readonly configured = signal(false);
  readonly validationLabel = signal('Validacion no informada');
  readonly limit = signal(0);
  readonly formats = signal<EvidenceFormat[]>([]);
  readonly accept = signal('');
  help():string {return evidenceHelp(this.formats(),this.limit());}
  readonly file = signal<File | null>(null);
  readonly instant = instant;
  canChange(): boolean { return this.session.has('tasks:transition') && !this.task()['completed_at']; }
  ngOnInit(): void { void this.load(); }
  async load(cursor = ''): Promise<void> {
    if (this.busy()) return;
    this.busy.set(true);
    if (!this.issue()?.conflict) this.issue.set(null);
    try {
      const page = await this.api.get<Page & { upload_limit_bytes: number; uploads_configured: boolean; validation_label?: string; allowed_types?:EvidenceFormat[]; accept?:string }>('/tasks/' + text(this.task(), 'id') + '/evidence', { limit: '5', ...(cursor ? { cursor } : {}) });
      this.rows.set(cursor ? [...this.rows(), ...page.items] : page.items); this.next.set(page.next_cursor ?? null);
      this.limit.set(page.upload_limit_bytes); this.formats.set(page.allowed_types ?? []); this.accept.set(page.accept ?? '');
      this.configured.set(page.uploads_configured && this.formats().length>0 && !!this.accept() && this.limit()>0);
      if(this.file() && (!evidenceFileAllowed(this.file()!,this.formats()) || this.file()!.size>this.limit()))this.file.set(null);
      this.validationLabel.set(page.validation_label || 'Validacion no informada');
    } catch (error) { if (!this.issue()?.conflict) this.issue.set(problem(error)); } finally { this.busy.set(false); }
  }
  choose(event: Event): void {
    const input = event.target as HTMLInputElement;
    const file = input.files?.[0] ?? null;
    this.invalid.set(''); this.file.set(null);
    if (file && (!file.size || file.size > this.limit())) this.invalid.set('El archivo esta vacio o excede el limite configurado.');
    else if (file && !evidenceFileAllowed(file,this.formats())) this.invalid.set('Tipo y extension no admitidos.');
    else this.file.set(file);
    if (!this.file()) input.value = '';
  }
  async upload(): Promise<void> {
    const file = this.file();
    if (!file || this.busy() || this.issue()?.conflict) return;
    this.busy.set(true); this.issue.set(null);
    try { await this.api.upload(this.task(), file); this.file.set(null); this.refresh.emit(); }
    catch (error) { this.issue.set(problem(error)); } finally { this.busy.set(false); }
  }
  discard(): void { this.file.set(null); this.issue.set(null); this.refresh.emit(); }
  async openUpload(row?: Row): Promise<Row | undefined> {
    if (!this.canChange() || !this.configured() || this.busy() || this.issue()?.conflict) return;
    const result = await firstValueFrom(this.dialog.open(EvidenceUpload,{width:'560px',maxWidth:'96vw',data:{task:this.task(),limit:this.limit(),validationLabel:this.validationLabel(),formats:this.formats(),accept:this.accept(),evidence:row}}).afterClosed());
    if (result) this.refresh.emit();
    return result;
  }
  async modify(row: Row): Promise<void> {
    if (!this.canChange() || this.busy() || this.issue()?.conflict) return;
    const result = await firstValueFrom(this.dialog.open(Editor,{width:'560px',maxWidth:'96vw',data:{
      title:'Modificar evidencia',message:'El archivo original se conserva. Puedes editar su descripcion o reemplazarlo por un archivo nuevo verificado.',
      fields:[{key:'description',label:'Descripcion de evidencia',type:'textarea',max:2000,value:row['description'] ?? ''},reason()],
      actions:this.configured() ? [{label:'Reemplazar archivo',icon:'upload_file',run:async () => { const saved = await this.openUpload(row); return saved ? {action_complete:true} : undefined; }}] : [],
      submit:(values:Row) => this.api.command('/evidence/' + text(row,'id') + '/metadata',{...values,expected_version:version(this.task())}),
    }}).afterClosed());
    if (result === true || result === 'reload') this.refresh.emit();
  }
  async remove(row: Row): Promise<void> {
    if (!this.canChange() || this.busy() || this.issue()?.conflict) return;
    const result = await firstValueFrom(this.dialog.open(Editor,{width:'560px',maxWidth:'96vw',data:{
      title:'Eliminar evidencia',confirm:'Confirmar anulacion',message:'La evidencia se anulara para uso operativo. El archivo y su historial se conservan para auditoria.',
      fields:[reason()],submit:(values:Row) => this.api.command('/evidence/' + text(row,'id') + '/withdrawals',{...values,expected_version:version(this.task())}),
    }}).afterClosed());
    if (result === true || result === 'reload') this.refresh.emit();
  }
  async download(row: Row): Promise<void> {
    if (this.busy()) return;
    this.busy.set(true);
    if (!this.issue()?.conflict) this.issue.set(null);
    try {
      const blob = await this.api.download(text(row, 'id'));
      const url = URL.createObjectURL(blob), anchor = document.createElement('a');
      try { anchor.href = url; anchor.download = text(row, 'original_name'); anchor.click(); }
      finally { URL.revokeObjectURL(url); }
    } catch (error) { if (!this.issue()?.conflict) this.issue.set(problem(error)); } finally { this.busy.set(false); }
  }
}