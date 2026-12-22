import { ChangeDetectionStrategy as OcoteChangeDetection } from '@angular/core';
import { Component, DestroyRef, inject, signal } from '@angular/core';
import { FormControl, FormGroup, ReactiveFormsModule, ValidatorFn, Validators } from '@angular/forms';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatButtonModule } from '@angular/material/button';
import { MatInputModule } from '@angular/material/input';
import { MatSelectModule } from '@angular/material/select';
import { MatCheckboxModule } from '@angular/material/checkbox';
import { MatIconModule } from '@angular/material/icon';
import { Row } from '../core/api';
import { problem, Problem } from '../core/problem';
import { Feedback } from './feedback';
import { FieldHelpComponent } from './field-help';
import { FormNoteComponent } from './form-note';
import { fieldGuidance, formGuidance } from './form-guidance';
import { RichTextEditor } from './rich-text-editor';
import { RouterLink } from '@angular/router';

export interface Option { value: string; label: string; disabled?: boolean; }
export interface Field {
  key: string; label: string; type?: 'rich' | 'text' | 'textarea' | 'secret' | 'date' | 'datetime-local' | 'time' | 'number' | 'decimal' | 'password' | 'email' | 'select' | 'multi' | 'check';
  required?: boolean; min?: number; max?: number; pattern?: string; options?: Option[]; value?: unknown; hint?: string;
  preserveWhitespace?: boolean; help?: string;
  disabled?: boolean;
  requiredWhen?: { key: string; values: string[] };
}
export interface EditorAction { label: string; icon: string; run: () => Promise<Row | undefined>; }
export interface EditData { title: string; fields: Field[]; actions?: EditorAction[]; evidenceLink?: string; note?: string; message?: string; confirm?: string; validate?: (values: Row) => string | null; submit: (values: Row) => Promise<unknown>; }
export function reason(): Field { return { key: 'reason', label: 'Motivo', type: 'textarea', required: true, min: 10, max: 2000, hint: 'Justificacion de la operacion actual.' }; }
export function textValidator(field: Field): ValidatorFn {
  return control => {
    if (typeof control.value !== 'string') return null;
    const value = field.preserveWhitespace ? control.value : control.value.trim();
    if (!value) return field.required ? { required: true } : null;
    if (field.min !== undefined && value.length < field.min) return { minlength: true };
    if (field.max !== undefined && value.length > field.max) return { maxlength: true };
    if (field.pattern && !new RegExp(field.pattern).test(value)) return { pattern: true };
    if (field.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) return { email: true };
    return null;
  };
}
export function options(rows: Row[], label = 'name', value = 'id'): Option[] {
  return rows.map(row => ({ value: String(row[value] ?? ''), label: String(row[label] ?? row[value] ?? '') }));
}
export function integerValue(value: unknown): unknown {
  if (typeof value !== 'string') return value;
  const trimmed = value.trim();
  return /^-?\d+$/.test(trimmed) ? Number(trimmed) : trimmed === '' ? null : value;
}
export const integerValidator: ValidatorFn = control => control.value == null || control.value === '' || Number.isSafeInteger(integerValue(control.value)) ? null : { integer: true };
export function decimalValue(value: unknown): unknown {
  if (typeof value !== 'string') return value;
  const trimmed = value.trim();
  return /^-?\d+(\.\d{1,4})?$/.test(trimmed) ? Number(trimmed) : trimmed === '' ? null : value;
}
export const decimalValidator: ValidatorFn = control => {
  const value = decimalValue(control.value);
  return value == null || value === '' || typeof value === 'number' && Number.isFinite(value)
    && Math.abs(value) < 100000000000000 && !/\.\d{5}|e-([5-9]|\d{2,})$/i.test(String(value))
    ? null : { decimal: true };
};

@Component({
  changeDetection: OcoteChangeDetection.OnPush,
    imports: [RouterLink, MatIconModule, RichTextEditor, ReactiveFormsModule, MatDialogModule, MatButtonModule, MatInputModule, MatSelectModule, MatCheckboxModule, Feedback, FormNoteComponent, FieldHelpComponent],
    template: `<h2 mat-dialog-title>{{ data.title }}</h2><form [formGroup]="form" (ngSubmit)="save()" [attr.aria-busy]="busy()">
    <mat-dialog-content><ocote-form-note [text]="data.note ?? formGuidance(data.title)" /><ocote-feedback [issue]="issue()" />@if (data.message) { <p>{{ data.message }}</p> }<div class="field-grid">
      @for (field of data.fields; track field.key) {
        @if (field.type === 'check') { <div class="field-with-help"><mat-checkbox [formControlName]="field.key">{{ field.label }}</mat-checkbox><ocote-field-help [label]="field.label" [text]="fieldGuidance(field)" /></div> }
        @else if (field.type === 'rich') { <div class="wide"><label>{{field.label}}</label><ocote-rich-editor [label]="field.label" [formControlName]="field.key" />@if (form.controls[field.key].invalid) { <p class="problem" role="alert">Revisa {{field.label.toLowerCase()}}: maximo 10000 caracteres incluyendo formato.</p> }</div> }
        @else { <div class="field-with-help" [class.wide]="field.type === 'textarea' || field.type === 'secret'"><mat-form-field>
          <mat-label>{{ field.label }}</mat-label>
          @if (field.type === 'select' || field.type === 'multi') {
            <mat-select [formControlName]="field.key" [multiple]="field.type === 'multi'" [required]="required(field)">
              @if (!required(field) && field.type !== 'multi') { <mat-option [value]="null">Sin departamento</mat-option> }
              @for (option of field.options; track option.value) { <mat-option [value]="option.value" [disabled]="!!option.disabled">{{ option.label }}</mat-option> }
            </mat-select>
          } @else if (field.type === 'secret') { <textarea matInput [formControlName]="field.key" rows="4" [required]="!!field.required" [maxlength]="field.max ?? 65536" autocomplete="off" autocapitalize="off" spellcheck="false" style="-webkit-text-security:disc"></textarea> }
          @else if (field.type === 'textarea') { <textarea matInput [formControlName]="field.key" rows="3" [required]="!!field.required" [maxlength]="field.max ?? 10000"></textarea> }
          @else if (field.type === 'number' || field.type === 'decimal') { <input matInput type="number" [formControlName]="field.key" [required]="!!field.required" [min]="field.min ?? null" [max]="field.max ?? null" [step]="field.type === 'decimal' ? 0.0001 : 1"> }
          @else { <input matInput [type]="field.type ?? 'text'" [formControlName]="field.key" [required]="!!field.required"
              [attr.maxlength]="field.max" [attr.autocomplete]="field.type === 'password' ? 'new-password' : 'off'"> }
          @if (field.hint) { <mat-hint>{{ field.hint }}</mat-hint> }
          <mat-error>Revisa {{ field.label.toLowerCase() }}{{ field.type === 'number' ? ' (numero entero)' : '' }}{{ field.min && field.type !== 'number' ? ' (minimo ' + field.min + ' caracteres)' : '' }}.</mat-error>
        </mat-form-field><ocote-field-help [label]="field.label" [text]="fieldGuidance(field)" /></div> }
      }
    </div>@for (action of data.actions ?? []; track action.label) { <button mat-stroked-button type="button" [disabled]="busy() || !!issue()?.conflict" (click)="performAction(action)"><mat-icon>{{action.icon}}</mat-icon>{{action.label}}</button> }@if (data.evidenceLink) { <a mat-button [routerLink]="data.evidenceLink" fragment="evidencias" [mat-dialog-close]="'reload'">Ir a evidencias de la tarea</a> }@if (form.hasError('period')) { <p role="alert">El inicio no puede ser posterior al fin del periodo.</p> }
    @if (form.getError('command'); as message) { <p class="problem" role="alert">{{ message }}</p> }</mat-dialog-content><mat-dialog-actions align="end">
      <button mat-button type="button" [mat-dialog-close]="false" [disabled]="busy()">Cancelar</button>
      @if (issue()?.conflict) { <button mat-stroked-button type="button" [mat-dialog-close]="'reload'">Descartar cambios y recargar</button> }
      <button mat-flat-button type="submit" [disabled]="busy() || form.invalid || !!issue()?.conflict">{{ busy() ? 'Procesando...' : data.confirm ?? 'Guardar' }}</button>
    </mat-dialog-actions></form>`
})
export class Editor {
  readonly fieldGuidance = fieldGuidance;
  readonly formGuidance = formGuidance;
  readonly data = inject<EditData>(MAT_DIALOG_DATA);
  private readonly ref = inject(MatDialogRef<Editor>);
  readonly busy = signal(false);
  readonly issue = signal<Problem | null>(null);
  readonly form = new FormGroup<Record<string, FormControl>>({});
  constructor() {
    inject(DestroyRef).onDestroy(() => {
      for (const field of this.data.fields.filter(field => field.type === 'password' || field.type === 'secret')) {
        this.form.get(field.key)?.reset(null, { emitEvent: false });
        field.value = undefined;
      }
    });
    for (const field of this.data.fields) {
      const validators: ValidatorFn[] = [];
      if (field.required && field.type !== 'check') validators.push(Validators.required);
      if (field.requiredWhen) validators.push(control => this.required(field) && !control.value ? { required: true } : null);
      if (field.type === 'number' || field.type === 'decimal') {
        validators.push(field.type === 'decimal' ? decimalValidator : integerValidator);
        if (field.min !== undefined) validators.push(Validators.min(field.min));
        if (field.max !== undefined) validators.push(Validators.max(field.max));
      } else if (field.type === 'password' || field.type === 'secret') {
        if (field.min !== undefined) validators.push(Validators.minLength(field.min));
        if (field.max !== undefined) validators.push(Validators.maxLength(field.max));
      } else validators.push(textValidator(field));
      if (field.type === 'date') validators.push(control => {
        const value = control.value;
        if (!value) return null;
        const timestamp = Date.parse(value + 'T00:00:00Z');
        return /^\d{4}-\d{2}-\d{2}$/.test(value) && value >= '0001-01-01' && Number.isFinite(timestamp) && new Date(timestamp).toISOString().slice(0,10) === value ? null : { civilDate: true };
      });
      const value = field.key === 'reason' ? null : field.value ?? (field.type === 'check' ? false : field.type === 'multi' ? [] : null);
      const initial = field.type === 'number' ? integerValue(value) : field.type === 'decimal' ? decimalValue(value) : value;
      this.form.addControl(field.key, new FormControl({value:initial,disabled:!!field.disabled}, validators));
    }
    this.form.addValidators(group => {
      const start = group.get('start_date')?.value, due = group.get('due_date')?.value;
      return start && due && start > due ? { period: true } : null;
    });
    this.form.addValidators(group => {
      const message = this.data.validate?.(group.getRawValue());
      return message ? { command: message } : null;
    });
    this.form.updateValueAndValidity({ emitEvent: false });
    this.form.valueChanges.pipe(takeUntilDestroyed()).subscribe(() => {
      for (const field of this.data.fields.filter(field => field.requiredWhen)) this.form.controls[field.key].updateValueAndValidity({ emitEvent: false });
    });
  }
  required(field: Field): boolean {
    return !!field.required || !!field.requiredWhen?.values.includes(String(this.form.get(field.requiredWhen.key)?.value));
  }
  async performAction(action: EditorAction): Promise<void> {
    if (this.busy() || this.issue()?.conflict) return;
    this.busy.set(true); this.ref.disableClose = true;
    try { const values = await action.run(); if (values?.['action_complete']) this.ref.close(true); else if (values) this.form.patchValue(values); }
    catch (error) { this.issue.set(problem(error)); }
    finally { this.busy.set(false); this.ref.disableClose = false; }
  }
  async save(): Promise<void> {
    if (this.busy() || this.form.invalid || this.issue()?.conflict) return;
    this.busy.set(true); this.issue.set(null); this.ref.disableClose = true;
    try {
      const values = this.form.getRawValue();
      for (const field of this.data.fields) {
        const value = values[field.key];
        if (field.type === 'number') values[field.key] = integerValue(value);
        else if (field.type === 'decimal') values[field.key] = decimalValue(value);
        else if (typeof value === 'string' && field.type !== 'password' && field.type !== 'secret' && field.type !== 'date' && !field.preserveWhitespace) values[field.key] = value.trim();
      }
      await this.data.submit(values); this.ref.close(true);
    }
    catch (error) { this.issue.set(problem(error)); }
    finally { this.busy.set(false); this.ref.disableClose = false; }
  }
}