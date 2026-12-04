import { signal } from '@angular/core';
import { TestBed } from '@angular/core/testing';
import { MatDialog } from '@angular/material/dialog';
import { Router } from '@angular/router';
import { of, Subject } from 'rxjs';
import { EnterprisePage } from './admin/enterprise.page';
import { Api, Row } from './core/api';
import { brandingContrast, Configuration, contrast, passesAA } from './core/configuration';
import { Session } from './core/session';
import { Pager, Pagination } from './shared/pager';
import { codeLabel, modulePresentation } from './shared/presentation';

describe('F8 institutional contrast', () => {
  it('uses linear sRGB and requires unrounded AA in every state', () => {
    expect(contrast('#000000', '#FFFFFF')).toBe(21);
    expect(contrast('#FFFFFF', '#FFFFFF')).toBe(1);
    expect(contrast('#777777', '#FFFFFF')).toBeLessThan(4.5);
    expect(passesAA(brandingContrast({}))).toBeTrue();
    expect(passesAA(brandingContrast({ primary: '#FFFFFF' }))).toBeFalse();
    expect(passesAA(brandingContrast({ focus: '#AAAAAA' }))).toBeFalse();
    expect(passesAA(brandingContrast({ danger: '#000000' }))).toBeFalse();
    expect(passesAA(brandingContrast({ primary: 'not a color' }))).toBeFalse();
  });
});

describe('F8 configuration contracts', () => {
  const moduleCodes = ['subtasks','due_date_requests','kanban','timeline','analytics','evaluations','exports','integrations','calendar','comments','dependencies','impediments','tags','custom_fields','templates','recurrence','search','saved_views','notifications','email_notifications','corporate_messaging','calendar_feeds','sso','devops','api_keys','outgoing_webhooks','imports','executive_reports','advanced_operations'];
  it('names and categorizes every official module without aliases or unclassified labels', () => {
    expect(moduleCodes.length).toBe(29);
    for (const code of moduleCodes) {
      const entry = modulePresentation(code);
      expect(entry.name).toBe(codeLabel(code)); expect(entry.name).not.toBe(code);
      expect(entry.name).not.toBe('Sin clasificar'); expect(entry.category).not.toBe('Otros modulos');
      expect(entry.description.length).toBeGreaterThan(15);
    }
    expect(modulePresentation('future-module').name).toBe('Modulo no reconocido');
  });
  it('renders the module catalog and retains codes, versions and disabled controls', async () => {
    let submit: (values: Row) => Promise<unknown> = async () => undefined;
    const writes: Row[] = [];
    const modules = moduleCodes.map((code,index) => ({code,installed:index !== 28,enabled:index === 0 ? true : index === 1 ? null : false,version:7}));
    await TestBed.configureTestingModule({imports:[EnterprisePage],providers:[
      {provide:Configuration,useValue:{reload:async () => {},logo:() => null}},
      {provide:Api,useValue:{get:async () => ({modules}),command:async (_path: string,values:Row) => {writes.push(values);return {};}}},
      {provide:MatDialog,useValue:{open:(_component:unknown,config:{data:{title:string;submit:typeof submit}}) => {expect(config.data.title).toContain('Solicitudes de cambio de fecha');submit=config.data.submit;return {afterClosed:() => of(false)};}}},
    ]}).compileComponents();
    const fixture = TestBed.createComponent(EnterprisePage);
    fixture.detectChanges(); await fixture.whenStable(); fixture.detectChanges();
    const tabs = Array.from(fixture.nativeElement.querySelectorAll('[role="tab"]')) as HTMLElement[];
    tabs.find(tab => tab.textContent?.includes('Modulos'))!.click(); fixture.detectChanges();await fixture.whenStable();fixture.detectChanges();
    const rows = fixture.nativeElement.querySelectorAll('tbody tr') as NodeListOf<HTMLElement>;
    expect(rows.length).toBe(29);expect(fixture.nativeElement.textContent).not.toContain('Sin clasificar');
    expect(rows[0].textContent).toContain('Activo');expect(rows[1].textContent).toContain('Sin configurar');expect(rows[2].textContent).toContain('Inactivo');expect(rows[28].textContent).toContain('No instalado');
    expect(rows[28].querySelector('button')?.disabled).toBeTrue();
    for (let index=0;index<29;index++) {expect(rows[index].textContent).toContain(modulePresentation(moduleCodes[index]).category);expect(rows[index].querySelector('.module-description')?.textContent).toBe(modulePresentation(moduleCodes[index]).description);}
    rows[1].querySelector('button')!.click();
    await submit({enabled:true,current_password:'synthetic-only',reason:'Activacion sintetica'});
    expect(writes[0]['code']).toBe('due_date_requests');expect(writes[0]['expected_version']).toBe(7);
    expect(modules[1].enabled).toBeNull();
  });
  it('filters page choices from policy and resets a revoked choice to five', () => {
    const value = signal<Row | null>({ page_sizes: [5, 20] });
    const fixture = TestBed.configureTestingModule({ imports: [Pager], providers: [
      { provide: Configuration, useValue: { value } },
    ] }).createComponent(Pager);
    const state = new Pagination(), sizes: number[] = [];
    fixture.componentRef.setInput('state', state);
    fixture.componentInstance.sizeChange.subscribe(size => sizes.push(size));
    fixture.detectChanges();
    expect(fixture.componentInstance.sizes()).toEqual([5, 20]);
    state.resize(20); value.set({ page_sizes: [5] }); fixture.detectChanges();
    expect(fixture.componentInstance.sizes()).toEqual([5]);
    expect(sizes).toContain(5);
    value.set(null); fixture.detectChanges();
    expect(fixture.componentInstance.sizes()).toEqual([5]);
  });

  it('removes previously applied tokens when configuration fails', async () => {
    const configuration = TestBed.configureTestingModule({ providers: [
      { provide: Api, useValue: { get: async () => { throw Error('Synthetic unavailable'); } } },
      { provide: Session, useValue: { user: () => ({ id: 'synthetic' }) } },
      { provide: Router, useValue: { events: new Subject() } },
    ] }).inject(Configuration);
    document.documentElement.style.setProperty('--ocote-primary', '#000000');
    await configuration.reload();
    expect(configuration.value()).toBeNull();
    expect(document.documentElement.style.getPropertyValue('--ocote-primary')).toBe('');
  });

  it('shows the calendar date returned by the published API contract', async () => {
    let submit: (values: Row) => Promise<unknown> = async () => undefined;
    TestBed.configureTestingModule({ providers: [
      { provide: Configuration, useValue: {} },
      { provide: Api, useValue: { command: async () => ({ date: '2026-12-28' }) } },
      { provide: MatDialog, useValue: { open: (_component: unknown, options: { data: { submit: typeof submit } }) => {
        submit = options.data.submit; return { afterClosed: () => of(false) };
      } } },
    ] });
    const page = TestBed.runInInjectionContext(() => new EnterprisePage());
    page.calculate();
    await submit({ start_date: '2026-12-24', days: 1, mode: 'business' });
    expect(page.calculation()).toBe('Fecha resultante: 2026-12-28');
  });
});