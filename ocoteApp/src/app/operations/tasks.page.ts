import {
  ChangeDetectionStrategy,
  Component,
  DestroyRef,
  inject,
  OnInit,
  signal,
} from '@angular/core';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';
import { MatButtonModule } from '@angular/material/button';
import { MatDialog, MatDialogModule } from '@angular/material/dialog';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import { MatSelectModule } from '@angular/material/select';
import { firstValueFrom } from 'rxjs';
import { Api, Page, Row, text, version } from '../core/api';
import { Session } from '../core/session';
import { Problem, problem } from '../core/problem';
import { Editor, Field, options } from '../shared/editor';
import { Feedback } from '../shared/feedback';
import { Pager, Pagination } from '../shared/pager';
import { label, nested, progress } from '../shared/presentation';
import {
  CollaborationIndicators,
  creationMetadata,
  metadataPayload,
} from './collaboration';
import { Search } from './search';
import { Cancellation, canCancel } from './cancellation';

export const titleField = (row?: Row): Field => ({
  key: 'title',
  label: 'Titulo',
  required: true,
  max: 200,
  value: row?.['title'],
});
export const descriptionField = (row?: Row, label = 'Descripcion'): Field => ({
  key: 'description',
  label,
  type: 'rich',
  preserveWhitespace: true,
  max: 10000,
  value: row?.['description'] ?? '',
});
export const evidenceRequirementField = (row?: Row): Field => ({
  key: 'requires_evidence',
  label: 'Requiere evidencia para completar',
  type: 'check',
  value: row?.['requires_evidence'] ?? false,
  help: 'Bloquea el paso a Completado hasta adjuntar y seleccionar al menos una evidencia verificada de esta tarea. No bloquea etapas intermedias salvo que ellas exijan evidencia.',
});
export const dateField = (
  key: string,
  label: string,
  value?: unknown,
): Field => ({ key, label, type: 'date', required: true, value });

export async function executionCatalogs(api: Api, role: string) {
  const [workflow, priorities, assignees] = await Promise.all([
    api.get<{ stages: Row[]; transitions: Row[] }>('/catalogs/workflow'),
    api.all('/catalogs/priorities'),
    api.all('/catalogs/assignees'),
  ]);
  const fields: Field[] = [];
  let departments: Row[] = [];
  if (role !== 'colaborador') {
    const [plans, scopedDepartments, objectives] = await Promise.all([
      api.all('/annual-plans'),
      api.all('/catalogs/departments'),
      api.all('/objectives'),
    ]);
    departments = scopedDepartments;
    fields.push(
      {
        key: 'annual_plan_id',
        label: 'Plan',
        options: options(plans, 'title'),
      },
      {
        key: 'department_id',
        label: 'Departamento',
        options: options(departments),
      },
      {
        key: 'objective_id',
        label: 'Objetivo',
        options: options(objectives, 'title'),
      },
      {
        key: 'assignee_id',
        label: 'Responsable',
        options: options(assignees, 'display_name'),
      },
    );
  }
  fields.push(
    { key: 'stage_id', label: 'Etapa', options: options(workflow.stages) },
    { key: 'priority_id', label: 'Prioridad', options: options(priorities) },
    {
      key: 'punctuality_status',
      label: 'Puntualidad vigente',
      options: ['pending', 'on_time', 'late', 'overdue'].map((value) => ({
        value,
        label: label(value),
      })),
    },
  );
  return { workflow, assignees, departments, fields };
}

@Component({
  changeDetection: ChangeDetectionStrategy.OnPush,
  imports: [
    RouterLink,
    MatButtonModule,
    MatDialogModule,
    MatIconModule,
    MatTooltipModule,
    MatSelectModule,
    Feedback,
    Pager,
    CollaborationIndicators,
    Search,
  ],
  template: `<header class="page-heading">
      <div>
        <p class="eyebrow">EJECUCION</p>
        <h1>
          {{ session.user()?.role === 'colaborador' ? 'Mis tareas' : 'Tareas' }}
        </h1>
      </div>
      <div class="actions">
        <button
          mat-icon-button
          aria-label="Recargar tareas"
          matTooltip="Recargar"
          [disabled]="loading()"
          (click)="load()"
        >
          <mat-icon>refresh</mat-icon>
        </button>
        @if (session.has('tasks:manage')) {
          <button mat-flat-button (click)="create()">
            <mat-icon>add</mat-icon>Crear tarea
          </button>
        }
      </div>
    </header>
    <ocote-feedback [issue]="issue()" />
    <ocote-search
      (apply)="filterChanged('f9_filters', encodeFilters($event))"
    />
    <div class="filters">
      @for (filter of filters(); track filter.key) {
        <mat-form-field
          ><mat-label>{{ filter.label }}</mat-label
          ><mat-select
            [value]="query[filter.key] || ''"
            (selectionChange)="filterChanged(filter.key, $event.value)"
            ><mat-option value="">Todos</mat-option>
            @for (option of filter.options; track option.value) {
              <mat-option [value]="option.value">{{ option.label }}</mat-option>
            }
          </mat-select></mat-form-field
        >
      }
    </div>
    @if (loading()) {
      <p role="status">Cargando tareas...</p>
    } @else if (!rows().length) {
      <section class="empty-state">
        <mat-icon>task_alt</mat-icon>
        <h2>Sin tareas</h2>
        <p>No hay tareas para este alcance y filtros.</p>
      </section>
    } @else {
      <div class="table-wrap" role="region" aria-label="Tareas" tabindex="0">
        <table class="data-table">
          <thead>
            <tr>
              <th scope="col">Tarea</th>
              <th scope="col">Etapa</th>
              <th scope="col">Prioridad</th>
              <th scope="col">Responsable</th>
              <th scope="col">Compromiso original</th>
              <th scope="col">Compromiso vigente</th>
              <th scope="col">Puntualidad</th>
              <th scope="col">Avance</th>
              <th scope="col">Acciones</th>
            </tr>
          </thead>
          <tbody>
            @for (row of rows(); track row['id']) {
              <tr>
                <td>
                  <a [routerLink]="['/tareas', row['id']]">{{ row['title'] }}</a
                  ><small>{{ nested(row, 'objective')['title'] }}</small
                  ><ocote-collaboration-indicators [record]="row" />
                </td>
                <td>{{ stageName(row) }}</td>
                <td>{{ nested(row, 'priority')['name'] }}</td>
                <td>{{ assigneeName(row) }}</td>
                <td>{{ row['original_due_date'] }}</td>
                <td>{{ row['due_date'] }}</td>
                <td>
                  <span
                    class="status"
                    [class.bad]="
                      row['is_overdue'] || row['punctuality_status'] === 'late'
                    "
                    >{{ label(row['punctuality_status']) }}</span
                  >
                  @if (row['due_date_delta_days']) {
                    <small
                      >{{ row['due_date_delta_days'] }} dias frente al
                      original</small
                    >
                  }
                </td>
                <td class="numeric">
                  {{ progress(row['progress_percent']) }}
                  @if (row['pending_closure']) {
                    <small>Pendiente de cierre</small>
                  }
                </td>
                <td><div class="actions">@if (canRemove(row)) {
                  <button mat-icon-button aria-label="Editar tarea" matTooltip="Editar tarea" (click)="edit(row)"><mat-icon>edit</mat-icon></button>
                  <button mat-icon-button aria-label="Eliminar tarea" matTooltip="Eliminar tarea" (click)="remove(row)"><mat-icon>delete_outline</mat-icon></button>
                }</div></td>
              </tr>
            }
          </tbody>
        </table>
      </div>
    }
    <ocote-pager
      [state]="pagination"
      [busy]="loading()"
      (navigate)="load($event)"
      (sizeChange)="resize($event)"
    />`,
})
export class TasksPage implements OnInit {
  private readonly api = inject(Api);
  private readonly dialog = inject(MatDialog);
  private readonly cancellation = inject(Cancellation);
  private readonly router = inject(Router);
  private readonly route = inject(ActivatedRoute);
  readonly session = inject(Session);
  readonly rows = signal<Row[]>([]);
  readonly filters = signal<Field[]>([]);
  readonly loading = signal(false);
  readonly issue = signal<Problem | null>(null);
  readonly pagination = new Pagination();
  readonly next = this.pagination.next;
  readonly cursor = this.pagination.cursor;
  readonly label = label;
  readonly nested = nested;
  readonly progress = progress;
  readonly query: Record<string, string> = {};
  readonly encodeFilters = JSON.stringify;
  canRemove(row: Row): boolean { return canCancel(this.session,'task',row); }
  async remove(row: Row): Promise<void> {
    try { if (await this.cancellation.open('task',row)) await this.load(); }
    catch (error) { this.issue.set(problem(error)); }
  }
  async edit(row: Row): Promise<void> {
    if (!this.canRemove(row)) return;
    try {
      const priorities = options(await this.api.all('/catalogs/priorities'));
      const result = await firstValueFrom(this.dialog.open(Editor,{width:'640px',maxWidth:'96vw',data:{
        title:'Editar tarea',fields:[titleField(row),descriptionField(row),evidenceRequirementField(row),{key:'priority_id',label:'Prioridad',type:'select',required:true,value:row['priority_id'],options:priorities}],
        submit:(values:Row) => this.api.command('/tasks/' + text(row,'id'),{...values,expected_version:version(row)},'PATCH'),
      }}).afterClosed());
      if (result) await this.load();
    } catch (error) { this.issue.set(problem(error)); }
  }
  private stages: Row[] = [];
  private assignees: Row[] = [];
  private epoch = 0;
  private request?: AbortController;
  private readonly destroy = inject(DestroyRef);
  private stageNames = new Map<string, string>();
  private assigneeNames = new Map<string, string>();
  stageName(row: Row): string {
    return this.stageNames.get(text(row, 'stage_id')) || 'Etapa no disponible';
  }
  assigneeName(row: Row): string {
    return (
      this.assigneeNames.get(text(row, 'assignee_id')) ||
      (row['assignee_id'] === this.session.user()?.id
        ? this.session.user()!.display_name
        : 'Responsable no disponible')
    );
  }
  ngOnInit(): void {
    this.destroy.onDestroy(() => {
      ++this.epoch;
      this.request?.abort();
    });
    for (const key of [
      'annual_plan_id',
      'department_id',
      'objective_id',
      'assignee_id',
      'stage_id',
      'priority_id',
      'punctuality_status',
    ]) {
      const value = this.route.snapshot.queryParamMap.get(key);
      if (value) this.query[key] = value;
    }
    void this.loadFilters();
    void this.load();
  }
  async loadFilters(): Promise<void> {
    try {
      const catalogs = await executionCatalogs(
        this.api,
        this.session.user()?.role ?? '',
      );
      this.stages = catalogs.workflow.stages;
      this.assignees = catalogs.assignees;
      this.filters.set(catalogs.fields);
      this.stageNames = new Map(
        this.stages.map((row) => [text(row, 'id'), text(row, 'name')]),
      );
      this.assigneeNames = new Map(
        this.assignees.map((row) => [
          text(row, 'id'),
          text(row, 'display_name'),
        ]),
      );
    } catch (error) {
      this.issue.set(problem(error));
    }
  }
  filterChanged(key: string, value: string): void {
    if (value) this.query[key] = value;
    else delete this.query[key];
    void this.load();
  }
  resize(size: number): void {
    if (this.pagination.resize(size)) void this.load();
  }
  async load(cursor = ''): Promise<void> {
    this.request?.abort();
    this.request = new AbortController();
    const epoch = ++this.epoch;
    this.loading.set(true);
    this.issue.set(null);
    try {
      const page = await this.api.get<Page>(
        '/tasks',
        {
          ...this.query,
          limit: String(this.pagination.size()),
          ...(cursor ? { cursor } : {}),
        },
        this.request.signal,
      );
      if (epoch === this.epoch) {
        this.rows.set(page.items);
        this.pagination.accept(cursor, page.next_cursor);
      }
    } catch (error) {
      if (epoch === this.epoch) {
        this.rows.set([]);
        this.issue.set(problem(error));
      }
    } finally {
      if (epoch === this.epoch) this.loading.set(false);
    }
  }
  async create(): Promise<void> {
    if (!this.session.has('tasks:manage')) return;
    try {
      const [plans, objectives] = await Promise.all([
        this.api.all('/annual-plans'),
        this.api.all('/objectives'),
      ]);
      const active = new Set(
        plans
          .filter((plan) => plan['status'] === 'active')
          .map((plan) => plan['id']),
      );
      let selected: Row | undefined;
      const result = await firstValueFrom(
        this.dialog
          .open(Editor, {
            width: '560px',
            maxWidth: '96vw',
            data: {
              title: 'Seleccionar objetivo',
              confirm: 'Continuar',
              fields: [
                {
                  key: 'objective_id',
                  label: 'Objetivo de un plan activo',
                  type: 'select',
                  required: true,
                  options: options(
                    objectives.filter((row) =>
                      active.has(row['annual_plan_id']),
                    ),
                    'title',
                  ),
                },
              ],
              submit: async (values: Row) => {
                selected = objectives.find(
                  (row) => row['id'] === values['objective_id'],
                );
              },
            },
          })
          .afterClosed(),
      );
      if (result !== true || !selected) return;
      const objective = selected;
      const [assignees, priorities] = await Promise.all([
        this.api.all('/catalogs/assignees', {
          department_id: text(objective, 'department_id'),
        }),
        this.api.all('/catalogs/priorities'),
      ]);
      const metadata = await creationMetadata(
        this.api,
        'task',
        text(objective, 'department_id'),
      );
      let created: Row | undefined;
      const saved = await firstValueFrom(
        this.dialog
          .open(Editor, {
            width: '640px',
            maxWidth: '96vw',
            data: {
              title: 'Crear tarea · ' + text(objective, 'title'),
              fields: [
                titleField(),
                descriptionField(),
                evidenceRequirementField(),
                dateField('start_date', 'Inicio'),
                dateField('due_date', 'Compromiso'),
                {
                  key: 'assignee_id',
                  label: 'Responsable',
                  type: 'select',
                  required: true,
                  options: options(assignees, 'display_name'),
                },
                {
                  key: 'priority_id',
                  label: 'Prioridad',
                  type: 'select',
                  required: true,
                  options: options(priorities),
                },
                ...metadata,
              ],
              submit: async (values: Row) => {
                const base = Object.fromEntries(
                  Object.entries(values).filter(
                    ([key]) => !metadata.some((field) => field.key === key),
                  ),
                );
                created = await this.api.command('/tasks', {
                  ...base,
                  ...(metadata.length ? metadataPayload(values, metadata) : {}),
                  objective_id: objective['id'],
                });
              },
            },
          })
          .afterClosed(),
      );
      if (saved === true && created)
        await this.router.navigate(['/tareas', text(created, 'id')]);
    } catch (error) {
      this.issue.set(problem(error));
    }
  }
}
