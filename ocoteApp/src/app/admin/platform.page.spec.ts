import { EnvironmentInjector, Injector, runInInjectionContext } from '@angular/core';
import { TestBed } from '@angular/core/testing';
import { MAT_DIALOG_DATA, MatDialog, MatDialogRef } from '@angular/material/dialog';
import { MatSelect } from '@angular/material/select';
import { By } from '@angular/platform-browser';
import { provideNoopAnimations } from '@angular/platform-browser/animations';
import { of } from 'rxjs';
import { Api } from '../core/api';
import { EditData, Editor } from '../shared/editor';
import { PlatformPage } from './platform.page';

describe('F7 administrative platform', () => {
  let page: PlatformPage;
  let api: jasmine.SpyObj<Api>;
  let dialog: jasmine.SpyObj<MatDialog>;
  const instance = { id: 'synthetic', version: 3, primary_name: null, primary_contact: null, backup_name: null, backup_contact: null, custody_complete: false };
  beforeEach(async () => {
    api = jasmine.createSpyObj<Api>('Api', ['get', 'command']);
    api.get.and.callFake(async <T>(path: string): Promise<T> => (path === '/admin/health' ? { custody: instance, integrations: [], vault_available: true } : { items: [], keys: [] }) as T);
    api.command.and.resolveTo({});
    dialog = jasmine.createSpyObj<MatDialog>('MatDialog', ['open']);
    dialog.open.and.returnValue({ afterClosed: () => of(false) } as never);
    await TestBed.configureTestingModule({ imports: [PlatformPage], providers: [provideNoopAnimations(), { provide: Api, useValue: api }, { provide: MatDialog, useValue: dialog }] }).compileComponents();
    page = TestBed.runInInjectionContext(() => new PlatformPage());
  });
  const data = (dialog: jasmine.SpyObj<MatDialog>) => dialog.open.calls.mostRecent().args[1]?.data as EditData;
  it('loads health and metadata without a secret read endpoint', async () => {
    await page.load();
    expect(page.custody()?.['custody_complete']).toBeFalse();
    expect(page.secrets()).toEqual([]);
    expect(api.get.calls.allArgs().map(args => args[0])).toEqual(['/admin/health', '/admin/vault']);
  });
  it('replaces an exact secret without prefilling it', async () => {
    page.secret({ owner_id: 'synthetic-owner', purpose: 'backup', version: 2 });
    const edit = data(dialog);
    expect(edit.fields.find(field => field.key === 'value')?.value).toBeUndefined();
    await edit.submit({ value: ' exact synthetic secret ', reason: 'Synthetic replacement' });
    expect(api.command).toHaveBeenCalledWith('/admin/vault/synthetic-owner/backup', { value: ' exact synthetic secret ', reason: 'Synthetic replacement', expected_version: 2 }, 'PUT');
  });
  it('does not prefill local provider defaults', () => {
    page.configure('clamav');
    expect(data(dialog).fields.filter(field => field.key !== 'reason').every(field => field.value === undefined)).toBeTrue();
  });
  it('uses Spanish display labels while preserving technical provider and purpose values', async () => {
    page.configure('local_storage');
    expect(data(dialog).title).toBe('Configurar Almacenamiento privado local');
    expect(page.lastCheck({ last_check: { result_code:'VERIFIED' } })).toBe('Verificado');
    page.secret();
    expect(data(dialog).fields.find(field => field.key === 'purpose')?.options).toContain({ value:'backup',label:'Copias de seguridad' });
    expect(page.reference({ owner_id:'technical-reference',owner_name:'Ana Lopez' }, 'owner_id')).toBe('Ana Lopez');
    expect(page.reference({ owner_id:'technical-reference' }, 'owner_id')).toBe('Nombre no disponible');
  });
  it('prefills only the server-provided storage path and preserves explicit configuration', async () => {
    page.health.set({ default_local_storage_root: 'C:\\private\\instances\\synthetic\\evidence' });
    page.configure('local_storage');
    expect(data(dialog).fields.find(field => field.key === 'root')?.value).toBe('C:\\private\\instances\\synthetic\\evidence');
    await data(dialog).submit({ root: 'C:\\private\\chosen', reason: 'Explicit local provider' });
    expect(api.command).toHaveBeenCalledWith('/admin/integrations/local_storage', { config: { root: 'C:\\private\\chosen' }, expected_version: 0, reason: 'Explicit local provider' }, 'PUT');
    page.configure('local_storage', { version: 3, config: { root: 'D:\\existing\\evidence' } });
    expect(data(dialog).fields.find(field => field.key === 'root')?.value).toBe('D:\\existing\\evidence');
  });
  it('binds provider tests to the loaded version', async () => {
    page.test({ kind: 'clamav', version: 5 });
    api.command.and.resolveTo({ passed: false });
    await data(dialog).submit({ reason: 'Synthetic failed test' });
    expect(api.command).toHaveBeenCalledWith('/admin/integrations/clamav/test', { reason: 'Synthetic failed test', expected_version: 5 });
    expect(page.notice()).toContain('fallida');
  });
  it('retains explicit null custody instead of inventing operators', async () => {
    await page.load(); page.editCustody();
    await data(dialog).submit({ reason: 'Synthetic incomplete custody' });
    expect(api.command).toHaveBeenCalledWith('/admin/custody', { primary_name: null, primary_contact: null, backup_name: null, backup_contact: null, reason: 'Synthetic incomplete custody', expected_version: 3 }, 'PATCH');
  });
  it('reports an unavailable health request', async () => {
    api.get.and.rejectWith({ status: 503 });
    await page.load();
    expect(page.health()).toBeNull();
    expect(page.issue()).not.toBeNull();
  });
  it('renders the actual standalone template with health and all four tabs', async () => {
    const fixture = TestBed.createComponent(PlatformPage);
    fixture.detectChanges(); await fixture.whenStable(); fixture.detectChanges();
    expect(fixture.nativeElement.querySelector('h1').textContent).toContain('Salud y custodia');
    expect(fixture.nativeElement.querySelectorAll('[role=tab]').length).toBe(4);
  });
  it('offers exactly three validation providers without executable paths', async () => {
    const fixture = TestBed.createComponent(PlatformPage);
    fixture.detectChanges(); await fixture.whenStable(); fixture.detectChanges();
    (fixture.nativeElement.querySelectorAll('[role=tab]')[1] as HTMLElement).click();
    fixture.detectChanges(); await fixture.whenStable(); fixture.detectChanges();
    const select: MatSelect = fixture.debugElement.query(By.directive(MatSelect)).componentInstance;
    expect(select.options.map(option => option.value)).toEqual(['windows_defender', 'clamav', 'structural_only']);
    page.configure('windows_defender');
    expect(data(dialog).fields.map(field => field.key)).toEqual(['timeout', 'reason']);
  });
  it('requires explicit risk acceptance password and reason before structural activation', () => {
    page.activation({ kind: 'structural_only', version: 3, is_active: false });
    const edit = data(dialog);
    const reference = { close: jasmine.createSpy('close'), disableClose: false };
    const editor = TestBed.runInInjectionContext(() => {
      const injector = TestBed.inject(EnvironmentInjector);
      return runInInjectionContext(Injector.create({ providers: [{ provide: MAT_DIALOG_DATA, useValue: edit }, { provide: MatDialogRef, useValue: reference }], parent: injector }), () => new Editor());
    });
    editor.form.patchValue({ is_active: true, current_password: 'synthetic-password', reason: 'Explicit risk acceptance' });
    expect(editor.form.invalid).toBeTrue();
    editor.form.controls['risk_accepted'].setValue(true);
    expect(editor.form.valid).toBeTrue();
    editor.form.controls['reason'].setValue('');
    expect(editor.form.invalid).toBeTrue();
  });
  it('distinguishes antivirus from structural-only health without claiming antivirus', async () => {
    api.get.and.callFake(async <T>(path: string): Promise<T> => (path === '/admin/health' ? { custody: instance, integrations: [], vault_available: true, antimalware_disabled: true, file_validation_label: 'Validada solo en formato (sin antivirus)' } : { items: [], keys: [] }) as T);
    const fixture = TestBed.createComponent(PlatformPage);
    fixture.detectChanges(); await fixture.whenStable(); fixture.detectChanges();
    expect(fixture.nativeElement.textContent).toContain('Validada solo en formato (sin antivirus)');
    expect(fixture.nativeElement.textContent).toContain('desactivado por decision auditada');
  });
});