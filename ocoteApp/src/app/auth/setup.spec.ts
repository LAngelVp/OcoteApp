import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { TestBed } from '@angular/core/testing';
import { By } from '@angular/platform-browser';
import { MatSelect } from '@angular/material/select';
import { provideNoopAnimations } from '@angular/platform-browser/animations';
import { Router } from '@angular/router';
import { localPasswordValid, SetupPage } from './setup.page';

describe('First-run setup', () => {
  let page: SetupPage;
  let http: HttpTestingController;
  let router: jasmine.SpyObj<Router>;
  beforeEach(() => {
    router = jasmine.createSpyObj('Router', ['navigateByUrl']); router.navigateByUrl.and.resolveTo(true);
    TestBed.configureTestingModule({ imports: [SetupPage], providers: [provideHttpClient(), provideHttpClientTesting(), provideNoopAnimations(), { provide: Router, useValue: router }] });
    const fixture = TestBed.createComponent(SetupPage); page = fixture.componentInstance; http = TestBed.inject(HttpTestingController);
  });
  afterEach(() => { http.verify(); });
  function credentials() { page.localAvailable.set(true); page.connection.patchValue({ postgres_password: 'Synthetic-Postgres-2026!', runtime_password: 'Synthetic-Runtime-2026!', migrator_password: 'Synthetic-Migrator-2026!' }); }
  it('validates integrated local settings without manual SQL roles or host fields', async () => {
    credentials(); const pending = page.test(); const request = http.expectOne('/api/v1/setup/local-checks');
    expect(request.request.body.database).toBe('ocoteAppDatabase'); expect(request.request.body.port).toBe(5432);
    expect(request.request.body.data_directory).toBe('postgres-data'); expect(request.request.body.host).toBeUndefined();
    request.flush({ portable_verified: true }); await pending; expect(page.step()).toBe(2); expect(page.connection.controls.postgres_password.value).toBe('Synthetic-Postgres-2026!'); expect(page.connection.controls.runtime_password.value).toBe('Synthetic-Runtime-2026!');
  });
  it('requires verify-full and CA for external PostgreSQL', async () => {
    credentials(); page.connection.patchValue({ mode: 'managed', host: 'pg.example.invalid', ca_pem: 'synthetic public CA' });
    const pending = page.test(); const request = http.expectOne('/api/v1/setup/connection-tests');
    expect(request.request.body.sslmode).toBe('verify-full'); expect(request.request.body.ca_pem).toBe('synthetic public CA');
    expect(request.request.body.postgres_password).toBeUndefined(); expect(request.request.body.data_directory).toBeUndefined();
    request.flush({ test_id: 'b'.repeat(32) }); await pending; expect(page.step()).toBe(2);
  });
  it('keeps unavailable database blocked from installation', async () => {
    credentials(); const pending = page.test(); http.expectOne('/api/v1/setup/local-checks').flush({ code: 'SETUP_LOCAL_PORT_IN_USE', request_id: 'synthetic-request' }, { status: 409, statusText: 'Conflict' });
    await pending; expect(page.step()).toBe(0); expect(page.issue()?.requestId).toBe('synthetic-request'); await page.install(); http.expectNone('/api/v1/setup/local-install');
  });
  it('redirects sealed instances and disables irreversible resubmission', async () => {
    const pending = page.ngOnInit(); http.expectOne('/api/v1/setup/status').flush({ code: 'SETUP_SEALED' }, { status: 403, statusText: 'Forbidden' });
    await Promise.resolve(); await Promise.resolve();
    http.expectOne('/api/v1/setup-mode').flush({ mode: 'runtime' });
    await pending; expect(page.blocked()).toBeTrue(); expect(router.navigateByUrl).toHaveBeenCalledWith('/login', { replaceUrl: true });
    await page.test(); http.expectNone('/api/v1/setup/connection-tests'); http.expectNone('/api/v1/setup/local-checks');
  });
  it('does not redirect to login when a sealed error still reports Setup', async () => {
    const pending = page.ngOnInit();
    http.expectOne('/api/v1/setup/status').flush({ code: 'SETUP_SEALED' }, { status: 403, statusText: 'Forbidden' });
    await Promise.resolve(); await Promise.resolve();
    http.expectOne('/api/v1/setup-mode').flush({ mode: 'setup' });
    await pending;
    expect(page.blocked()).toBeTrue(); expect(router.navigateByUrl).not.toHaveBeenCalled();
    http.expectNone('/api/v1/auth/sso/providers');
  });
  it('returns expired pairing to the first step without login or runtime calls', async () => {
    page.pairing.controls.code.setValue('expired-synthetic-code');
    const pending = page.pair();
    http.expectOne('/api/v1/setup/pair').flush({ code: 'SETUP_CAPABILITY_INVALID' }, { status: 403, statusText: 'Forbidden' });
    await pending;
    expect(page.step()).toBe(0); expect(page.blocked()).toBeFalse();
    expect(page.issue()?.message).toContain('Generar nuevo codigo');
    expect(router.navigateByUrl).not.toHaveBeenCalled();
    page.pairing.controls.code.setValue('renewed-synthetic-code');
    const renewed = page.pair();
    http.expectOne('/api/v1/setup/pair').flush({ session_code: 'renewed-session' });
    await renewed; expect(page.step()).toBe(1);
    http.expectNone('/api/v1/auth/sso/providers'); http.expectNone('/api/v1/auth/login');
  });
  it('does not send external secrets without CA', async () => {
    credentials(); page.connection.controls.mode.setValue('managed'); await page.test(); http.expectNone('/api/v1/setup/connection-tests'); expect(page.issue()).not.toBeNull();
  });
  it('moves the rendered linear stepper after successful pairing', async () => {
    const fixture = TestBed.createComponent(SetupPage);
    const component = fixture.componentInstance;
    fixture.detectChanges();
    http.expectOne('/api/v1/setup/status').flush({ code: 'SETUP_CAPABILITY_INVALID' }, { status: 403, statusText: 'Forbidden' });
    component.pairing.controls.code.setValue('synthetic-capability');
    const pending = component.pair();
    http.expectOne('/api/v1/setup/pair').flush({ session_code: 'synthetic-session', local_portable_available: true, head: '20261130_0012', timezones: ['America/Mexico_City'] }); await pending;
    expect(component.targetHead()).toBe('20261130_0012');
    component.admin.controls.timezone.setValue('UTC'); expect(component.admin.controls.timezone.invalid).toBeTrue();
    fixture.detectChanges(); await fixture.whenStable(); fixture.detectChanges();
    expect(fixture.nativeElement.querySelector('[aria-current="step"]').textContent).toContain('PostgreSQL');
  });
  it('renders exactly Local versus Nube and keeps database readonly in both modes', async () => {
    const fixture = TestBed.createComponent(SetupPage); const component = fixture.componentInstance;
    fixture.detectChanges(); http.expectOne('/api/v1/setup/status').flush({ code: 'SETUP_CAPABILITY_INVALID' }, { status: 403, statusText: 'Forbidden' });
    fixture.detectChanges(); await fixture.whenStable();
    const select: MatSelect = fixture.debugElement.query(By.directive(MatSelect)).componentInstance;
    expect(select.options.map(option => option.value)).toEqual(['local', 'managed']);
    for (const mode of ['local', 'managed']) {
      component.connection.controls.mode.setValue(mode); fixture.detectChanges();
      const database: HTMLInputElement = fixture.nativeElement.querySelector('#setup-database');
      expect(database.readOnly).toBeTrue(); expect(database.value).toBe('ocoteAppDatabase');
      expect(!!fixture.nativeElement.querySelector('[formcontrolname="postgres_password"]')).toBe(mode === 'local');
      expect(!!fixture.nativeElement.querySelector('[formcontrolname="host"]')).toBe(mode === 'managed');
    }
  });
  it('explains each setup step and keeps help outside labels without submitting', async () => {
    const fixture = TestBed.createComponent(SetupPage);
    fixture.detectChanges();
    http.expectOne('/api/v1/setup/status').flush({ code:'SETUP_CAPABILITY_INVALID' }, { status:403,statusText:'Forbidden' });
    fixture.detectChanges(); await fixture.whenStable();
    expect(fixture.nativeElement.querySelectorAll('ocote-form-note').length).toBe(4);
    expect(fixture.nativeElement.querySelectorAll('ocote-field-help').length).toBeGreaterThan(15);
    expect(fixture.nativeElement.querySelector('mat-label ocote-field-help')).toBeNull();
    (fixture.nativeElement.querySelector('ocote-field-help button') as HTMLButtonElement).click();
    http.expectNone('/api/v1/setup/pair');
    http.expectNone('/api/v1/setup/local-install');
  });
  it('rejects weak passwords repeated passwords and invalid local port before HTTP', async () => {
    credentials(); page.connection.controls.postgres_password.setValue('weak'); await page.test(); http.expectNone('/api/v1/setup/local-checks');
    expect(localPasswordValid('aaaaaaaaaaaaaaaa')).toBeFalse(); expect(localPasswordValid('Synthetic-Postgres-2026!')).toBeTrue();
    credentials(); page.connection.controls.port.setValue(0); await page.test(); http.expectNone('/api/v1/setup/local-checks');
    credentials(); page.connection.controls.port.setValue(5432); page.connection.controls.runtime_password.setValue(page.connection.controls.migrator_password.value);
    await page.test(); http.expectNone('/api/v1/setup/local-checks'); expect(page.issue()).not.toBeNull();
  });
  for (const status of [400, 422]) it('preserves the captured installation on validation ' + status, async () => {
    credentials(); const checked = page.test();
    http.expectOne('/api/v1/setup/local-checks').flush({ portable_verified: true }); await checked;
    page.admin.patchValue({ display_name: 'Synthetic operator', email: 'synthetic@example.invalid', password: 'Synthetic-Admin-2026!', confirmation: 'Synthetic-Admin-2026!', timezone: 'America/Mexico_City', reason: 'Explicit synthetic installation' });
    page.review(); page.approval.setValue(true);
    const values = page.admin.getRawValue(); const connection = page.connection.getRawValue();
    const pending = page.install();
    http.expectOne('/api/v1/setup/local-install').flush({ code: 'VALIDATION_ERROR', request_id: 'synthetic-validation' }, { status, statusText: 'Validation' });
    await pending;
    expect(page.blocked()).toBeFalse(); expect(page.admin.getRawValue()).toEqual(values);
    expect(page.connection.getRawValue()).toEqual(connection); expect(page.approval.value).toBeTrue();
    expect(page.issue()?.requestId).toBe('synthetic-validation'); expect(router.navigateByUrl).not.toHaveBeenCalled();
  });
  it('matches exact password lengths, Unicode classes and administrator independence', () => {
    expect(localPasswordValid('a'.repeat(14))).toBeFalse();
    expect(localPasswordValid('Aa1' + 'x'.repeat(11))).toBeTrue();
    expect(localPasswordValid('Aa1' + 'x'.repeat(126))).toBeFalse();
    expect(localPasswordValid('Aa1' + ' '.repeat(11))).toBeTrue();
    expect(localPasswordValid('Aa1' + 'x'.repeat(10) + '\n')).toBeFalse();
    expect(localPasswordValid('é'.repeat(12) + 'A²')).toBeTrue();
    expect(localPasswordValid('é'.repeat(12) + 'A½')).toBeFalse();
    page.admin.controls.password.setValue('a'.repeat(12));
    expect(page.admin.controls.password.valid).toBeTrue();
    page.admin.controls.password.setValue('😀'.repeat(12));
    expect(page.admin.controls.password.valid).toBeTrue();
    page.admin.controls.password.setValue('a'.repeat(129));
    expect(page.admin.controls.password.invalid).toBeTrue();
    credentials(); page.admin.patchValue({ password: 'Synthetic-Runtime-2026!', confirmation: 'different' });
    expect(page.admin.hasError('independentAdmin')).toBeTrue();
    expect(page.fieldIssue(page.admin.controls.password)).toContain('distinta');
    expect(page.fieldIssue(page.admin.controls.confirmation)).toContain('coincidir');
  });
  it('validates text boundaries and the backend email pattern without an extra local-part limit', () => {
    page.admin.controls.display_name.setValue('   '); expect(page.admin.controls.display_name.invalid).toBeTrue();
    page.admin.controls.display_name.setValue('a'.repeat(120)); expect(page.admin.controls.display_name.valid).toBeTrue();
    page.admin.controls.display_name.setValue('a'.repeat(121)); expect(page.admin.controls.display_name.invalid).toBeTrue();
    page.admin.controls.email.setValue('a'.repeat(70) + '@example.test'); expect(page.admin.controls.email.valid).toBeTrue();
    for (const value of ['missing-at.test', 'a@no-dot', 'a b@example.test', 'a'.repeat(250) + '@a.test']) {
      page.admin.controls.email.setValue(value); expect(page.admin.controls.email.invalid).toBeTrue();
    }
    page.admin.controls.reason.setValue('x'.repeat(2000)); expect(page.admin.controls.reason.valid).toBeTrue();
    page.admin.controls.reason.setValue('x'.repeat(2001)); expect(page.admin.controls.reason.invalid).toBeTrue();
    page.admin.controls.timezone.setValue('Invalid/Nowhere'); expect(page.admin.controls.timezone.invalid).toBeTrue();
  });
  it('validates external host, approved IP, CA and SQL password lengths before HTTP', async () => {
    page.connection.controls.mode.setValue('managed');
    page.connection.patchValue({ host: 'pg.example.test', approved_address: '127.0.0.1', ca_pem: 'public CA', runtime_password: 'a', migrator_password: 'b' });
    page.connection.controls.host.setValue('127.0.0.1'); await page.test();
    http.expectNone('/api/v1/setup/connection-tests'); expect(page.fieldIssue(page.connection.controls.host)).toContain('no una IP');
    page.connection.controls.host.setValue('pg.example.test');
    for (const address of ['0.0.0.0', '::', '224.0.0.1', 'ff02::1', '001.2.3.4', '999.2.3.4']) {
      page.connection.controls.approved_address.setValue(address); expect(page.connection.controls.approved_address.invalid).toBeTrue();
    }
    page.connection.controls.approved_address.setValue('2001:db8::1'); expect(page.connection.controls.approved_address.valid).toBeTrue();
    page.connection.controls.ca_pem.setValue('PRIVATE KEY'); expect(page.connection.controls.ca_pem.invalid).toBeTrue();
    page.connection.controls.ca_pem.setValue('x'.repeat(65537)); expect(page.connection.controls.ca_pem.invalid).toBeTrue();
    page.connection.controls.runtime_password.setValue('x'.repeat(1024)); expect(page.connection.controls.runtime_password.valid).toBeTrue();
    page.connection.controls.runtime_password.setValue('x'.repeat(1025)); expect(page.connection.controls.runtime_password.invalid).toBeTrue();
  });
  it('keeps a rendered 422 form visible, marks rejected fields and preserves all inputs', async () => {
    const fixture = TestBed.createComponent(SetupPage); page = fixture.componentInstance;
    fixture.detectChanges(); http.expectOne('/api/v1/setup/status').flush({ code: 'SETUP_CAPABILITY_INVALID' }, { status: 403, statusText: 'Forbidden' });
    credentials(); const checked = page.test(); http.expectOne('/api/v1/setup/local-checks').flush({ portable_verified: true }); await checked;
    page.admin.patchValue({ display_name: 'Synthetic operator', email: 'synthetic@example.test', password: 'Synthetic-Admin-2026!', confirmation: 'Synthetic-Admin-2026!', timezone: 'America/Mexico_City', reason: 'Explicit synthetic installation' });
    page.review(); page.approval.setValue(true); const values = page.admin.getRawValue(), sql = page.connection.getRawValue();
    const pending = page.install();
    http.expectOne('/api/v1/setup/local-install').flush({ code: 'VALIDATION_ERROR', field_errors: [{ path: ['admin', 'email'], rule: 'string_pattern_mismatch' }, { path: ['organization_timezone'], rule: 'value_error' }] }, { status: 422, statusText: 'Validation' });
    await pending; fixture.detectChanges(); await fixture.whenStable(); fixture.detectChanges();
    expect(page.blocked()).toBeFalse(); expect(page.step()).toBe(2);
    expect(page.admin.getRawValue()).toEqual(values); expect(page.connection.getRawValue()).toEqual(sql);
    expect(page.admin.controls.email.hasError('backend')).toBeTrue(); expect(page.admin.controls.timezone.hasError('backend')).toBeTrue();
    expect(fixture.nativeElement.querySelector('mat-stepper')).not.toBeNull();
    expect(fixture.nativeElement.textContent).not.toContain('Instalacion no disponible');
    expect(fixture.nativeElement.querySelectorAll('mat-error').length).toBeGreaterThan(0);
    expect(fixture.nativeElement.querySelectorAll('mat-hint').length).toBeGreaterThan(10);
    expect(router.navigateByUrl).not.toHaveBeenCalled();
    page.admin.controls.email.setValue('corrected@example.test'); expect(page.admin.controls.email.hasError('backend')).toBeFalse();
  });
  it('blocks true service failure rather than allowing irreversible resubmission', async () => {
    credentials(); const pending = page.test();
    http.expectOne('/api/v1/setup/local-checks').flush({ code: 'SETUP_LOCAL_RECOVERY_REQUIRED' }, { status: 503, statusText: 'Unavailable' });
    await pending; expect(page.blocked()).toBeTrue(); await page.install(); http.expectNone('/api/v1/setup/local-install');
  });
  it('prepares and installs local cluster together with the explicit administrator', async () => {
    credentials(); let pending = page.test(); http.expectOne('/api/v1/setup/local-checks').flush({ portable_verified: true }); await pending;
    page.admin.patchValue({ display_name: 'Synthetic operator', email: 'synthetic@example.invalid', password: 'Synthetic-Admin-2026!', confirmation: 'Synthetic-Admin-2026!', timezone: 'America/Mexico_City', reason: 'Explicit synthetic installation' });
    page.review(); page.approval.setValue(true); pending = page.install(); const request = http.expectOne('/api/v1/setup/local-install');
    expect(request.request.body.local.database).toBe('ocoteAppDatabase'); expect(request.request.body.admin.role).toBe('admin'); expect(request.request.body.test_id).toBeUndefined();
    request.flush({ state: 'sealed' }); await pending; expect(router.navigateByUrl).toHaveBeenCalledWith('/login', { replaceUrl: true }); expect(page.blocked()).toBeTrue();
  });
});