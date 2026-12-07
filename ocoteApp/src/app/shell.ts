import { ChangeDetectionStrategy as OcoteChangeDetection } from '@angular/core';
import { Component, inject, signal } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import { Session } from './core/session';
import { Configuration } from './core/configuration';
import { Feedback } from './shared/feedback';
import { LogoImage } from './shared/logo-image';
import { problem, Problem } from './core/problem';

@Component({
  changeDetection: OcoteChangeDetection.OnPush,
    imports: [RouterLink, RouterLinkActive, RouterOutlet, MatButtonModule, MatIconModule, MatTooltipModule, Feedback, LogoImage],
    host: { class: 'app-shell', '[class.nav-compact]': 'navCollapsed()' },
    template: `<a class="skip-link" href="#contenido">Saltar al contenido</a>
    <header class="app-header"><a class="brand" routerLink="/tareas" aria-label="OCOTE, espacio de trabajo">@if (configuration.logo(); as logo) { <picture><img class="brand-custom" [src]="logo" width="256" height="256" [alt]="configuration.branding()['organization_name'] || 'OCOTE'" (error)="configuration.logoFailed()"></picture> } @else { <picture><img ocoteLogo class="brand-wordmark" src="/logos/ocote-text.webp" width="1000" height="327" alt="OCOTE"><img ocoteLogo class="brand-isotype" src="/logos/ocote-icon.png" width="256" height="256" alt="OCOTE"></picture> }</a>
      <button class="nav-toggle" mat-icon-button [attr.aria-label]="navCollapsed() ? 'Expandir navegacion' : 'Contraer navegacion'" [matTooltip]="navCollapsed() ? 'Expandir navegacion' : 'Contraer navegacion'" [attr.aria-expanded]="!navCollapsed()" aria-controls="main-navigation" (click)="navCollapsed.set(!navCollapsed())"><mat-icon>{{ navCollapsed() ? 'menu' : 'menu_open' }}</mat-icon></button>
      <div class="header-context"><span class="environment">LOCAL</span><div class="account"><a routerLink="/perfil">{{ session.user()?.display_name }} <small>{{ session.user()?.role }}</small></a>
      <button mat-icon-button aria-label="Cerrar sesion" matTooltip="Cerrar sesion" [disabled]="leaving()" (click)="logout()"><mat-icon>logout</mat-icon></button></div></div></header>
    <div class="app-layout"><nav id="main-navigation" class="main-nav" aria-label="Principal"><p class="nav-label">ESPACIO DE TRABAJO</p>
      @if (session.user()?.role !== 'colaborador') { <a routerLink="/planes" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Planes" matTooltip="Planes" [matTooltipDisabled]="!navCollapsed()"><mat-icon>calendar_month</mat-icon><span class="nav-text">Planes</span></a>
      <a routerLink="/objetivos" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Objetivos" matTooltip="Objetivos" [matTooltipDisabled]="!navCollapsed()"><mat-icon>flag</mat-icon><span class="nav-text">Objetivos</span></a> }
      <a routerLink="/tareas" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Tareas" matTooltip="Tareas" [matTooltipDisabled]="!navCollapsed()"><mat-icon>task_alt</mat-icon><span class="nav-text">Tareas</span></a>
      @if (configuration.enabled('notifications') || configuration.enabled('calendar') && configuration.enabled('calendar_feeds')) { <a routerLink="/mi-actividad" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Mi actividad" matTooltip="Mi actividad" [matTooltipDisabled]="!navCollapsed()"><mat-icon>notifications</mat-icon><span class="nav-text">Mi actividad</span></a> }
      @if (configuration.enabled('kanban')) { <a routerLink="/kanban" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Kanban" matTooltip="Kanban" [matTooltipDisabled]="!navCollapsed()"><mat-icon>view_kanban</mat-icon><span class="nav-text">Kanban</span></a> }
      @if (configuration.enabled('timeline')) { <a routerLink="/timeline" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Timeline" matTooltip="Timeline" [matTooltipDisabled]="!navCollapsed()"><mat-icon>timeline</mat-icon><span class="nav-text">Timeline</span></a> }
      @if (configuration.enabled('templates') && session.user()?.role !== 'colaborador') { <a routerLink="/plantillas" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Plantillas" matTooltip="Plantillas" [matTooltipDisabled]="!navCollapsed()"><mat-icon>content_copy</mat-icon><span class="nav-text">Plantillas</span></a> }
      @if (session.has('date-requests:create')) { <a routerLink="/solicitudes-fecha" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Solicitudes de fecha" matTooltip="Solicitudes de fecha" [matTooltipDisabled]="!navCollapsed()"><mat-icon>event_repeat</mat-icon><span class="nav-text">Solicitudes de fecha</span></a> }
      @if (session.has('analytics:read') && configuration.enabled('analytics')) { <a routerLink="/analitica" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Analitica" matTooltip="Analitica" [matTooltipDisabled]="!navCollapsed()"><mat-icon>monitoring</mat-icon><span class="nav-text">Analitica</span></a> }
      @if (session.has('evaluations:read')) { <a routerLink="/evaluaciones" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Evaluaciones" matTooltip="Evaluaciones" [matTooltipDisabled]="!navCollapsed()"><mat-icon>fact_check</mat-icon><span class="nav-text">Evaluaciones</span></a> }
      @if (configuration.enabled('imports') && session.user()?.role !== 'colaborador') { <a routerLink="/importaciones" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Importaciones" matTooltip="Importaciones" [matTooltipDisabled]="!navCollapsed()"><mat-icon>upload_file</mat-icon><span class="nav-text">Importaciones</span></a> }
      @if (configuration.enabled('executive_reports') && session.has('exports:read')) { <a routerLink="/reportes-ejecutivos" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Reportes ejecutivos" matTooltip="Reportes ejecutivos" [matTooltipDisabled]="!navCollapsed()"><mat-icon>description</mat-icon><span class="nav-text">Reportes ejecutivos</span></a> }
      @if (session.has('administration:manage')) { <p class="nav-label">ADMINISTRACION</p>
        @for (item of adminLinks; track item.path) { <a [routerLink]="'/administracion/' + item.path" routerLinkActive="active" ariaCurrentWhenActive="page" [attr.aria-label]="item.label" [matTooltip]="item.label" [matTooltipDisabled]="!navCollapsed()"><mat-icon>{{ item.icon }}</mat-icon><span class="nav-text">{{ item.label }}</span></a> }
      }<a routerLink="/perfil" routerLinkActive="active" ariaCurrentWhenActive="page" aria-label="Mi perfil" matTooltip="Mi perfil" [matTooltipDisabled]="!navCollapsed()"><mat-icon>account_circle</mat-icon><span class="nav-text">Mi perfil</span></a>
    </nav><main id="contenido" class="workspace" tabindex="-1"><ocote-feedback [issue]="issue()" /><router-outlet (activate)="focusContent()" /></main></div>`
})
export class Shell {
  readonly session = inject(Session);
  readonly configuration = inject(Configuration);
  readonly navCollapsed = signal(false);
  readonly leaving = signal(false);
  readonly issue = signal<Problem | null>(null);
  readonly adminLinks = [
    { path: 'infraestructura', label: 'Salud y custodia', icon: 'health_and_safety' },
    { path: 'configuracion', label: 'Configuracion', icon: 'tune' },
    { path: 'colaboracion', label: 'Colaboracion', icon: 'forum' },
    { path: 'notificaciones', label: 'Notificaciones', icon: 'notifications_active' },
    { path: 'integraciones', label: 'Integraciones', icon: 'hub' },
    { path: 'operaciones', label: 'Operaciones avanzadas', icon: 'storage' },
    { path: 'departamentos', label: 'Departamentos', icon: 'domain' },
    { path: 'usuarios', label: 'Usuarios', icon: 'group' },
    { path: 'etapas', label: 'Etapas', icon: 'account_tree' },
    { path: 'transiciones', label: 'Transiciones', icon: 'sync_alt' },
    { path: 'prioridades', label: 'Prioridades', icon: 'low_priority' },
    { path: 'horizontes', label: 'Horizontes', icon: 'date_range' },
    { path: 'parametros', label: 'Parametros', icon: 'settings' },
    { path: 'auditoria', label: 'Auditoria', icon: 'history' },
    { path: 'releases', label: 'Releases', icon: 'inventory_2' },
  ];
  focusContent(): void { queueMicrotask(() => document.getElementById('contenido')?.focus()); }
  async logout(): Promise<void> {
    this.leaving.set(true); this.issue.set(null);
    try { await this.session.logout(); } catch (error) { this.issue.set(problem(error)); }
    finally { this.leaving.set(false); }
  }
}

@Component({
  changeDetection: OcoteChangeDetection.OnPush,
    imports: [RouterLink, MatButtonModule], template: `<section class="empty-state"><h1>Acceso no disponible</h1><p>Esta ruta no esta disponible para tu cuenta.</p><a mat-stroked-button routerLink="/tareas">Volver a tareas</a></section>`
})
export class UnavailablePage {}