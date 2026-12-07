import { ChangeDetectionStrategy as OcoteChangeDetection } from '@angular/core';
import { HttpClient, HttpContext, HttpErrorResponse } from '@angular/common/http';
import { afterNextRender, Component, inject, Injector, OnDestroy, OnInit, signal, viewChild } from '@angular/core';
import { AbstractControl, FormControl, FormGroup, ReactiveFormsModule, ValidatorFn, Validators } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatCheckboxModule } from '@angular/material/checkbox';
import { MAT_FORM_FIELD_DEFAULT_OPTIONS, MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { MatSelectModule } from '@angular/material/select';
import { MatStepper, MatStepperModule } from '@angular/material/stepper';
import { Router } from '@angular/router';
import { firstValueFrom } from 'rxjs';
import { Problem, problem } from '../core/problem';
import { NO_SESSION, Session } from '../core/session';
import { Feedback } from '../shared/feedback';
import { FormNoteComponent } from '../shared/form-note';
import { FieldHelpComponent } from '../shared/field-help';
import { LogoImage } from '../shared/logo-image';
import { localPasswordValid, setupAddress, setupCA, setupDataPath, setupEmail, setupHost, setupLength, setupPort, setupTrim } from './setup.validation';
export { localPasswordValid } from './setup.validation';

@Component({
  changeDetection: OcoteChangeDetection.OnPush,
  providers: [{ provide: MAT_FORM_FIELD_DEFAULT_OPTIONS, useValue: { subscriptSizing: 'dynamic' } }],
  imports: [ReactiveFormsModule, MatButtonModule, MatCheckboxModule, MatFormFieldModule,
    MatIconModule, MatInputModule, MatSelectModule, MatStepperModule, Feedback, FormNoteComponent, FieldHelpComponent, LogoImage],
  template: `<main class="setup-page"><header><img ocoteLogo src="/logos/ocote-complete.webp" width="240" height="132" alt="OCOTE"><h1>Instalacion inicial</h1></header>
    <ocote-feedback [issue]="issue()" />
    @if (blocked()) { <section role="status"><h2>Instalacion no disponible</h2></section> }
    @else { <mat-stepper orientation="vertical" [selectedIndex]="step()" linear>
      <mat-step [completed]="step() > 0" [editable]="step() === 0 && !busy()"><ng-template matStepLabel>Emparejar equipo</ng-template>
        <form (ngSubmit)="pair()" [formGroup]="pairing"><ocote-form-note text="Vincula este asistente con el equipo que estas preparando. Emparejar comprueba el codigo temporal y permite continuar; todavia no instala ni crea cuentas." /><div class="field-with-help"><mat-form-field><mat-label>Capacidad de instalacion</mat-label><input matInput [errorStateMatcher]="fieldMatcher" type="password" autocomplete="off" formControlName="code"><mat-hint>Copia el codigo exacto de un uso. Vigencia: 15 minutos; no agregues espacios.</mat-hint><mat-error>{{ fieldIssue(pairing.controls.code) }}</mat-error></mat-form-field><ocote-field-help label="Capacidad de instalacion" text="Introduce el codigo temporal que muestra OCOTE en este equipo o te entrega el responsable de la instalacion. Confirma que puedes preparar esta instalacion; no es una contrasena de usuario." /></div>
          <button mat-flat-button type="submit" [disabled]="busy() || pairing.invalid"><mat-icon>link</mat-icon>Emparejar</button></form></mat-step>
      <mat-step [completed]="step() > 1" [editable]="!busy()"><ng-template matStepLabel>PostgreSQL</ng-template>
        <form [formGroup]="connection" (ngSubmit)="test()"><ocote-form-note text="Indica donde se guardaran los datos de OCOTE. Validar o probar comprueba los datos y permisos necesarios; la instalacion solo se realiza al confirmar el ultimo paso." /><div class="fields">
          <div class="field-with-help"><mat-form-field><mat-label>Modalidad</mat-label><mat-select [errorStateMatcher]="fieldMatcher" formControlName="mode"><mat-option value="local">Base de datos local (portable integrado)</mat-option><mat-option value="managed">Servidor externo / Nube</mat-option></mat-select><mat-hint>Local crea un destino nuevo; externo usa el servidor y CA aprobados.</mat-hint><mat-error>{{ fieldIssue(connection.controls.mode) }}</mat-error></mat-form-field><ocote-field-help label="Modalidad" text="Elige Local para guardar los datos en este equipo o Servidor externo para usar el destino aprobado por tu organizacion. Determina que datos de conexion necesitas." /></div>
          @if (connection.controls.mode.value === 'managed') {
            <div class="field-with-help"><mat-form-field><mat-label>Host PostgreSQL</mat-label><input matInput [errorStateMatcher]="fieldMatcher" formControlName="host" autocomplete="off"><mat-hint>1 a 253 caracteres: letras ASCII, numeros, punto, guion y dos puntos. Nombre para certificado, no IP.</mat-hint><mat-error>{{ fieldIssue(connection.controls.host) }}</mat-error></mat-form-field><ocote-field-help label="Host PostgreSQL" text="Copia el nombre del servidor de datos que te indique soporte. Se utiliza para conectar con el destino correcto y comprobar su certificado." /></div>
            <div class="field-with-help"><mat-form-field><mat-label>IP aprobada</mat-label><input matInput [errorStateMatcher]="fieldMatcher" formControlName="approved_address" autocomplete="off"><mat-hint>IPv4 o IPv6 aprobada. No 0.0.0.0, :: ni multicast; debe coincidir con el destino comprobado por soporte.</mat-hint><mat-error>{{ fieldIssue(connection.controls.approved_address) }}</mat-error></mat-form-field><ocote-field-help label="IP aprobada" text="Introduce la direccion del servidor aprobada por soporte. Evita conectar a otro equipo aunque tenga un nombre parecido." /></div>
          }
          <div class="field-with-help"><mat-form-field><mat-label>Puerto</mat-label><input matInput [errorStateMatcher]="fieldMatcher" type="number" formControlName="port" min="1" max="65535" step="1"><mat-hint>Entero de 1 a 65535, sin decimales. Local necesita puerto libre; habitual: 5432.</mat-hint><mat-error>{{ fieldIssue(connection.controls.port) }}</mat-error></mat-form-field><ocote-field-help label="Puerto" text="Indica el numero de conexion del servicio de datos. En Local debe estar libre; para un servidor externo utiliza el numero que indique soporte." /></div>
          <div class="field-with-help"><mat-form-field><mat-label>Base de datos</mat-label><input id="setup-database" matInput value="ocoteAppDatabase" readonly aria-readonly="true"><mat-hint>Nombre fijo exacto: ocoteAppDatabase. No se puede cambiar.</mat-hint></mat-form-field><ocote-field-help label="Base de datos" text="Este nombre esta reservado para los datos de OCOTE y no se modifica. Permite comprobar que la instalacion usa el destino esperado." /></div>
          @if (connection.controls.mode.value === 'local') {
            <div class="field-with-help"><mat-form-field><mat-label>Carpeta de datos (estado privado)</mat-label><input matInput [errorStateMatcher]="fieldMatcher" formControlName="data_directory" autocomplete="off"><mat-hint>1 a 500 caracteres, sin controles. Nueva y dentro del estado privado, sin enlaces; el servidor verifica la ruta.</mat-hint><mat-error>{{ fieldIssue(connection.controls.data_directory) }}</mat-error></mat-form-field><ocote-field-help label="Carpeta de datos (estado privado)" text="Indica una carpeta nueva dentro del espacio privado de esta instalacion. Alli se guardaran los datos; no selecciones una carpeta con una base existente." /></div>
            <div class="field-with-help"><mat-form-field><mat-label>Contrasena postgres local</mat-label><input matInput [errorStateMatcher]="fieldMatcher" type="password" autocomplete="new-password" formControlName="postgres_password"><mat-hint>{{ sqlHelp() }}</mat-hint><mat-error>{{ fieldIssue(connection.controls.postgres_password) }}</mat-error></mat-form-field><ocote-field-help label="Contrasena postgres local" text="Define una contrasena de administracion para la base local. Debe ser distinta de las otras dos; resguardala con la persona responsable de la instalacion." /></div>
          }
          <div class="field-with-help"><mat-form-field><mat-label>Rol runtime</mat-label><input matInput value="ocote_runtime" readonly><mat-hint>Cuenta fija ocote_runtime; no superusuario.</mat-hint></mat-form-field><ocote-field-help label="Rol runtime" text="Es la cuenta reservada que OCOTE utiliza para trabajar normalmente con los datos. No es una cuenta personal y su nombre no cambia." /></div>
          <div class="field-with-help"><mat-form-field><mat-label>Contrasena runtime</mat-label><input matInput [errorStateMatcher]="fieldMatcher" type="password" autocomplete="new-password" formControlName="runtime_password"><mat-hint>{{ sqlHelp() }}</mat-hint><mat-error>{{ fieldIssue(connection.controls.runtime_password) }}</mat-error></mat-form-field><ocote-field-help label="Contrasena runtime" text="Indica la contrasena de la cuenta de uso normal. En Local define una distinta de las otras dos; en un servidor externo usa la entregada por soporte." /></div>
          <div class="field-with-help"><mat-form-field><mat-label>Rol migrador</mat-label><input matInput value="ocote_migrador" readonly><mat-hint>Cuenta fija ocote_migrador, distinta de runtime.</mat-hint></mat-form-field><ocote-field-help label="Rol migrador" text="Es la cuenta reservada para instalar y actualizar la estructura de datos. Se mantiene separada de la cuenta de uso normal por seguridad." /></div>
          <div class="field-with-help"><mat-form-field><mat-label>Contrasena migrador</mat-label><input matInput [errorStateMatcher]="fieldMatcher" type="password" autocomplete="new-password" formControlName="migrator_password"><mat-hint>{{ sqlHelp() }}</mat-hint><mat-error>{{ fieldIssue(connection.controls.migrator_password) }}</mat-error></mat-form-field><ocote-field-help label="Contrasena migrador" text="Indica la contrasena para preparar o actualizar los datos. Debe ser distinta de la cuenta de uso normal; en un servidor externo solicitala a soporte." /></div>
        </div>
        @if (connection.controls.mode.value === 'managed') { <p class="tls"><mat-icon>verified_user</mat-icon>TLS verify-full obligatorio; se comprueba en el servidor.</p><div class="field-with-help wide"><mat-form-field><mat-label>Certificado CA PEM</mat-label><textarea matInput [errorStateMatcher]="fieldMatcher" formControlName="ca_pem" rows="5" spellcheck="false"></textarea><mat-hint>CA publica obligatoria, maximo 65536 caracteres; no PRIVATE KEY. El servidor verifica PEM y certificado.</mat-hint><mat-error>{{ fieldIssue(connection.controls.ca_pem) }}</mat-error></mat-form-field><ocote-field-help label="Certificado CA PEM" text="Pega el certificado publico que te entregue soporte, incluido su inicio y final. Sirve para comprobar la identidad del servidor; nunca pegues una clave privada." /></div> }
        @if (connection.controls.mode.value === 'local' && !localAvailable()) { <p role="status">PostgreSQL portable no incluido en este paquete.</p> }
        <button mat-flat-button type="submit" [disabled]="busy() || connection.invalid || (connection.controls.mode.value === 'local' && !localAvailable())"><mat-icon>storage</mat-icon>{{ connection.controls.mode.value === 'local' ? 'Validar instalacion local' : 'Probar conexion y permisos' }}</button></form></mat-step>
      <mat-step [completed]="step() > 2" [editable]="!busy()"><ng-template matStepLabel>Primer administrador</ng-template>
        <form [formGroup]="admin" (ngSubmit)="review()"><ocote-form-note text="Identifica a la persona que administrara OCOTE y acuerda la zona horaria oficial. Revisar permite comprobar estos datos; la cuenta se crea al confirmar la instalacion en el ultimo paso." /><div class="fields">
          <div class="field-with-help"><mat-form-field><mat-label>Nombre completo</mat-label><input matInput [errorStateMatcher]="fieldMatcher" formControlName="display_name" autocomplete="name"><mat-hint>1 a 120 caracteres tras recortar espacios exteriores; el esquema no exige solo letras.</mat-hint><mat-error>{{ fieldIssue(admin.controls.display_name) }}</mat-error></mat-form-field><ocote-field-help label="Nombre completo" text="Escribe el nombre de la persona responsable de administrar OCOTE. Permitira reconocer sus acciones dentro de la aplicacion." /></div>
          <div class="field-with-help"><mat-form-field><mat-label>Correo electronico</mat-label><input matInput [errorStateMatcher]="fieldMatcher" type="text" formControlName="email" autocomplete="username" inputmode="email"><mat-hint>Maximo 254 caracteres, usuario@dominio.con-punto; sin espacios ni otro @. Se guarda en minusculas.</mat-hint><mat-error>{{ fieldIssue(admin.controls.email) }}</mat-error></mat-form-field><ocote-field-help label="Correo electronico" text="Introduce el correo de esta persona. Se utilizara para identificar su cuenta de acceso." /></div>
          <div class="field-with-help"><mat-form-field><mat-label>Contrasena del administrador</mat-label><input matInput [errorStateMatcher]="fieldMatcher" type="password" autocomplete="new-password" formControlName="password"><mat-hint>12 a 128 caracteres; sin composicion adicional en el esquema. Espacios conservados. Distinta de todas las contrasenas PostgreSQL.</mat-hint><mat-error>{{ fieldIssue(admin.controls.password) }}</mat-error></mat-form-field><ocote-field-help label="Contrasena del administrador" text="Define una contrasena privada para la primera cuenta administradora. Es diferente de las contrasenas de conexion a los datos." /></div>
          <div class="field-with-help"><mat-form-field><mat-label>Confirmar contrasena</mat-label><input matInput [errorStateMatcher]="fieldMatcher" type="password" autocomplete="new-password" formControlName="confirmation"><mat-hint>Repite exactamente la contrasena, incluidos espacios y mayusculas.</mat-hint><mat-error>{{ fieldIssue(admin.controls.confirmation) }}</mat-error></mat-form-field><ocote-field-help label="Confirmar contrasena" text="Repite exactamente la contrasena del Administrador para evitar guardar una cuenta con un error de escritura." /></div>
          <div class="field-with-help"><mat-form-field><mat-label>Zona IANA</mat-label><input matInput [errorStateMatcher]="fieldMatcher" formControlName="timezone" placeholder="America/Mexico_City" list="setup-timezones"><mat-hint>Zona IANA disponible en el servidor, por ejemplo America/Mexico_City. No se usa la zona del dispositivo.</mat-hint><mat-error>{{ fieldIssue(admin.controls.timezone) }}</mat-error></mat-form-field><datalist id="setup-timezones">@for (zone of timezones(); track zone) { <option [value]="zone"></option> }</datalist><ocote-field-help label="Zona IANA" text="Introduce la zona horaria oficial acordada, por ejemplo America/Mexico_City. Se usara para las fechas del trabajo y no debe elegirse segun un viaje o ubicacion temporal." /></div>
          <div class="field-with-help"><mat-form-field><mat-label>Motivo</mat-label><textarea matInput [errorStateMatcher]="fieldMatcher" formControlName="reason" rows="2"></textarea><mat-hint>10 a 2000 caracteres tras recortar espacios exteriores.</mat-hint><mat-error>{{ fieldIssue(admin.controls.reason) }}</mat-error></mat-form-field><ocote-field-help label="Motivo" text="Explica por que se prepara esta instalacion y quien la solicita. La justificacion quedara registrada con la cuenta inicial." /></div>
        </div><button mat-flat-button type="submit" [disabled]="busy() || admin.invalid"><mat-icon>arrow_forward</mat-icon>Revisar instalacion</button></form></mat-step>
      <mat-step [editable]="false"><ng-template matStepLabel>Confirmar y sellar</ng-template>
        <ocote-form-note text="Revisa el destino y los datos antes de continuar. Instalar y sellar crea la instalacion y la primera cuenta; al terminar se cierra este asistente y no puede volver a usarse para crear otro Administrador." />
        <dl><dt>Revision</dt><dd>{{ targetHead() || 'Se confirma al emparejar' }}</dd><dt>Origen HTTPS</dt><dd>{{ origin }}</dd><dt>Estado</dt><dd>Instalacion nueva confirmada</dd></dl>
        <div class="field-with-help"><mat-checkbox [formControl]="approval">Confirmo el destino nuevo y el cierre irreversible del asistente</mat-checkbox><ocote-field-help label="Confirmacion de instalacion" text="Marca solo despues de comprobar que es un destino nuevo y que los datos son correctos. Autoriza la instalacion y el cierre definitivo del asistente." /></div>
        <p>El primer usuario se crea como Administrador activo, sin departamento. Confirmar es obligatorio; no se crean cuentas automaticamente.</p>
        <div class="actions"><button mat-flat-button type="button" (click)="install()" [disabled]="busy() || !approval.value || admin.invalid"><mat-icon>lock</mat-icon>{{ busy() ? 'Instalando...' : connection.controls.mode.value === 'local' ? 'Preparar e instalar' : 'Instalar y sellar' }}</button></div>
      </mat-step>
    </mat-stepper> }
  </main>`,
  styles: [`:host{display:block}.setup-page{max-width:960px;margin:0 auto;padding:24px;box-sizing:border-box}header{border-bottom:1px solid var(--ocote-primary);margin-bottom:24px}header img{display:block;width:200px;height:110px;object-fit:contain}h1{font-size:28px;line-height:1.2}h2{font-size:22px}form{padding-top:16px}.fields{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:0 16px}mat-form-field{min-width:0;width:100%}button{border-radius:8px;max-width:100%;height:auto;min-height:44px;white-space:normal}.wide{width:100%}.tls{display:flex;align-items:center;gap:8px}.actions{margin-top:24px}dd{margin:0 0 16px;overflow-wrap:anywhere}mat-checkbox{display:block}*{letter-spacing:0}@media(max-width:480px){.setup-page{padding:16px 8px}h1{font-size:24px}}`],
})
export class SetupPage implements OnInit, OnDestroy {
  private readonly http = inject(HttpClient);
  private readonly session = inject(Session);
  private readonly router = inject(Router);
  private readonly injector = inject(Injector);
  private readonly wizard = viewChild(MatStepper);
  private code = '';
  private testedConnection: Record<string, unknown> | null = null;
  private testId = '';
  readonly origin = window.location.origin;
  readonly step = signal(0);
  readonly busy = signal(false);
  readonly blocked = signal(false);
  readonly localAvailable = signal(false);
  readonly issue = signal<Problem | null>(null);
  readonly timezones = signal<string[]>([]);
  readonly targetHead = signal('');
  readonly fieldMatcher = { isErrorState: (control: FormControl | null) => !!control?.touched && !!this.fieldIssue(control) };
  readonly sqlHelp = () => this.connection.controls.mode.value === 'local'
    ? '14 a 128 caracteres; al menos 3 clases: minusculas, mayusculas, numeros, simbolos. Sin controles. Espacios permitidos y conservados. Las tres contrasenas deben ser distintas.'
    : '1 a 1024 caracteres, sin composicion adicional en este esquema. Espacios conservados. Runtime y migrador deben ser distintos.';
  readonly pairing = new FormGroup({ code: new FormControl('', { nonNullable: true, validators: [Validators.required] }) });
  readonly connection = new FormGroup({
    mode: new FormControl('local', { nonNullable: true }), host: new FormControl('127.0.0.1', { nonNullable: true, validators: [Validators.required] }),
    approved_address: new FormControl('127.0.0.1', { nonNullable: true, validators: [Validators.required] }),
    port: new FormControl(5432, { nonNullable: true, validators: [Validators.required, setupPort] }),
    runtime_password: new FormControl('', { nonNullable: true, validators: [Validators.required] }),
    migrator_password: new FormControl('', { nonNullable: true, validators: [Validators.required] }),
    ca_pem: new FormControl('', { nonNullable: true }),
    data_directory: new FormControl('postgres-data', { nonNullable: true }),
    postgres_password: new FormControl('', { nonNullable: true }),
  }, { validators: group => {
    const local = group.get('mode')?.value === 'local';
    const values = (local ? ['postgres_password', 'runtime_password', 'migrator_password'] : ['runtime_password', 'migrator_password'])
      .map(name => group.get(name)?.value).filter(value => typeof value === 'string' && value.length);
    return new Set(values).size !== values.length ? { independentSQL: true } : null;
  } });
  readonly admin = new FormGroup({
    display_name: new FormControl('', { nonNullable: true, validators: [setupLength(1, 120, true)] }),
    email: new FormControl('', { nonNullable: true, validators: [setupLength(1, 254, true), setupEmail] }),
    password: new FormControl('', { nonNullable: true, validators: [setupLength(12, 128)] }),
    confirmation: new FormControl('', { nonNullable: true, validators: [Validators.required] }),
    timezone: new FormControl('', { nonNullable: true, validators: [control => {
      const value = setupTrim(control.value);
      if (this.timezones().length) return this.timezones().includes(value) ? null : { timezone: true };
      try { new Intl.DateTimeFormat('es', { timeZone: value }); return value ? null : { timezone: true }; }
      catch { return { timezone: true }; }
    }] }),
    reason: new FormControl('', { nonNullable: true, validators: [setupLength(10, 2000, true)] }),
  }, { validators: group => {
    const password = group.get('password')?.value;
    const sql: Record<string, unknown> = this.testedConnection ?? this.connection.getRawValue();
    const errors = { ...(password && ['postgres_password', 'runtime_password', 'migrator_password'].some(name => password === sql[name]) ? { independentAdmin: true } : {}),
      ...(group.get('confirmation')?.value !== password ? { confirmation: true } : {}) };
    return Object.keys(errors).length ? errors : null;
  } });
  readonly approval = new FormControl(false, { nonNullable: true });
  private readonly subscription = this.connection.valueChanges.subscribe(() => { this.testId = ''; this.testedConnection = null; this.admin.updateValueAndValidity({ emitEvent: false }); });
  private readonly modeSubscription = this.connection.controls.mode.valueChanges.subscribe(() => this.applyMode());
  private applyMode(): void {
    const local = this.connection.controls.mode.value === 'local';
    const strong: ValidatorFn = control => typeof control.value === 'string' && localPasswordValid(control.value) ? null : { strength: true };
    this.connection.controls.mode.setValidators(control => ['local', 'managed'].includes(control.value) ? null : { mode: true });
    this.connection.controls.host.setValidators(local ? [] : [setupLength(1, 253, true), setupHost]);
    this.connection.controls.approved_address.setValidators(local ? [] : [setupAddress]);
    this.connection.controls.ca_pem.setValidators(local ? [] : [setupLength(1, 65536, true), setupCA]);
    this.connection.controls.postgres_password.setValidators(local ? [setupLength(14, 128), strong] : []);
    this.connection.controls.data_directory.setValidators(local ? [setupLength(1, 500, true), setupDataPath] : []);
    for (const control of [this.connection.controls.runtime_password, this.connection.controls.migrator_password]) {
      control.setValidators(local ? [setupLength(14, 128), strong] : [setupLength(1, 1024)]);
    }
    for (const control of Object.values(this.connection.controls)) control.updateValueAndValidity({ emitEvent: false });
  }
  private options() { return { context: new HttpContext().set(NO_SESSION, true), headers: { 'X-Setup-Code': this.code } }; }
  fieldIssue(control: AbstractControl): string {
    const errors = control.errors ?? {};
    if (errors['backend']) return this.validationMessage(errors['backend']);
    if (errors['length']) return `Usa de ${errors['length'].min} a ${errors['length'].max} caracteres.`;
    if (errors['required']) return 'Completa este campo.';
    if (errors['strength']) return 'Usa al menos 3 clases de caracteres y ningun control; revisa la ayuda.';
    if (errors['email']) return 'Usa un correo con @ y dominio con punto, sin espacios.';
    if (errors['port']) return 'El puerto debe ser un entero de 1 a 65535.';
    if (errors['host']) return 'Usa un nombre de servidor, no una IP; solo letras ASCII, numeros, punto, guion y dos puntos.';
    if (errors['address']) return 'Usa una IP IPv4 o IPv6 valida, no vacia/indeterminada ni multicast.';
    if (errors['ca']) return 'Se requiere CA publica; no incluyas PRIVATE KEY.';
    if (errors['path']) return 'La ruta no admite caracteres de control.';
    if (errors['timezone']) return 'Elige una zona IANA disponible en el servidor.';
    if (errors['mode']) return 'Selecciona Local o Servidor externo.';
    if (control === this.admin.controls.confirmation && this.admin.hasError('confirmation')) return 'La confirmacion debe coincidir exactamente.';
    if (control === this.admin.controls.password && this.admin.hasError('independentAdmin')) return 'La contrasena del Administrador debe ser distinta de todas las contrasenas PostgreSQL.';
    if ([this.connection.controls.postgres_password, this.connection.controls.runtime_password, this.connection.controls.migrator_password].includes(control as FormControl<string>) && this.connection.hasError('independentSQL')) return 'Las contrasenas PostgreSQL deben ser distintas.';
    return '';
  }
  private validationMessage(rule: string): string {
    const messages: Record<string, string> = {
      string_too_short: 'El valor es demasiado corto; revisa la longitud indicada.',
      string_too_long: 'El valor es demasiado largo; revisa el limite indicado.',
      string_pattern_mismatch: 'El formato no cumple el patron permitido.',
      int_type: 'Se requiere un numero entero.', int_parsing: 'Se requiere un numero entero.',
      int_from_float: 'No se permiten decimales.', greater_than_equal: 'El valor esta por debajo del minimo.',
      less_than_equal: 'El valor supera el maximo.', missing: 'Completa este campo.',
    };
    return messages[rule] ?? 'El servidor rechazo el campo; revisa sus requisitos.';
  }
  private markValidationFields(error: HttpErrorResponse): void {
    const fields = error.error?.field_errors ?? (Array.isArray(error.error?.detail) ? error.error.detail : []);
    if (!Array.isArray(fields)) return;
    let target = this.step();
    for (const entry of fields.slice(0, 32)) {
      const path = entry?.path ?? entry?.loc;
      if (!Array.isArray(path) || !path.every(part => typeof part === 'string')) continue;
      const parts = path.filter(part => part !== 'body');
      const name = parts.at(-1);
      const group: FormGroup = parts.includes('admin') || name === 'organization_timezone' ? this.admin : this.connection;
      const control = group.get(name === 'organization_timezone' ? 'timezone' : name ?? '');
      if (!control) continue;
      const rule = typeof (entry.rule ?? entry.type) === 'string' ? (entry.rule ?? entry.type) : 'value_error';
      control.setErrors({ ...control.errors, backend: rule }); control.markAsTouched();
      target = Math.min(target, group === this.admin ? 2 : 1);
    }
    if (target !== this.step()) this.advance(target);
  }
  private acceptTimezones(values?: string[], head?: string): void {
    if (Array.isArray(values) && values.every(value => typeof value === 'string')) this.timezones.set(values);
    if (typeof head === 'string' && /^\d{8}_\d{4}$/.test(head)) this.targetHead.set(head);
    this.admin.controls.timezone.updateValueAndValidity({ emitEvent: false });
  }
  async ngOnInit(): Promise<void> {
    this.applyMode();
    try { const status = await firstValueFrom(this.http.get<{ timezones?: string[]; head?: string }>('/api/v1/setup/status', this.options())); this.acceptTimezones(status.timezones, status.head); this.session.backendMode.set('setup'); }
    catch (error) {
      if (error instanceof HttpErrorResponse && error.error?.code === 'SETUP_CAPABILITY_INVALID') this.session.backendMode.set('setup');
      else { this.blocked.set(true); await this.fail(error); }
    }
  }
  async pair(): Promise<void> {
    this.pairing.markAllAsTouched();
    if (this.busy() || this.blocked() || this.pairing.invalid) return;
    this.code = this.pairing.controls.code.value;
    this.busy.set(true);
    try { const result = await firstValueFrom(this.http.post<{ session_code: string; local_portable_available?: boolean; timezones?: string[]; head?: string }>('/api/v1/setup/pair', {}, this.options())); this.code = result.session_code; this.localAvailable.set(result.local_portable_available === true); this.acceptTimezones(result.timezones, result.head); this.applyMode(); this.pairing.reset(); this.issue.set(null); this.advance(1); }
    catch (error) { this.code = ''; await this.fail(error); }
    finally { this.busy.set(false); }
  }
  async test(): Promise<void> {
    this.applyMode();
    if (this.busy() || this.blocked()) return;
    this.connection.markAllAsTouched();
    if (this.connection.invalid) {
      this.issue.set({ message: 'Revisa los campos de conexion y sus requisitos antes de continuar.', conflict: false }); return;
    }
    const values = this.connection.getRawValue();
    if (values.mode === 'local') {
      if (!this.localAvailable()) { this.issue.set({ message: 'PostgreSQL portable no incluido.', conflict: false }); return; }
      if (new Set([values.postgres_password, values.runtime_password, values.migrator_password]).size !== 3) {
        this.issue.set({ message: 'Las tres contrasenas locales deben ser distintas.', conflict: false }); return;
      }
      this.busy.set(true); this.testId = ''; this.testedConnection = null;
      const local = { database: 'ocoteAppDatabase', port: values.port, data_directory: values.data_directory,
        postgres_password: values.postgres_password, migrator_password: values.migrator_password, runtime_password: values.runtime_password };
      try {
        await firstValueFrom(this.http.post('/api/v1/setup/local-checks', local, this.options()));
        this.testedConnection = local;
        this.issue.set(null); this.advance(2);
      } catch (error) { await this.fail(error); }
      finally { this.busy.set(false); }
      return;
    }
    if (values.mode === 'managed' && !values.ca_pem.trim()) { this.issue.set({ message: 'Se requiere certificado CA para TLS verify-full.', conflict: false }); return; }
    this.testId = ''; this.testedConnection = null; this.busy.set(true);
    const body = { mode: values.mode, host: values.host, approved_address: values.approved_address,
      port: values.port, ca_pem: values.ca_pem, runtime_password: values.runtime_password,
      migrator_password: values.migrator_password, sslmode: 'verify-full', database: 'ocoteAppDatabase', runtime_role: 'ocote_runtime', migrator_role: 'ocote_migrador' };
    try {
      const result = await firstValueFrom(this.http.post<{ test_id: string }>('/api/v1/setup/connection-tests', body, this.options()));
      this.testId = result.test_id; this.testedConnection = body;
      this.issue.set(null); this.advance(2);
    } catch (error) { await this.fail(error); }
    finally { this.busy.set(false); }
  }
  review(): void {
    this.admin.markAllAsTouched();
    if (this.admin.invalid || this.admin.controls.password.value !== this.admin.controls.confirmation.value) {
      this.issue.set({ message: 'Revisa los datos y la confirmacion de contrasena.', conflict: false }); return;
    }
    this.issue.set(null); this.advance(3);
  }
  async install(): Promise<void> {
    this.admin.markAllAsTouched();
    const local = this.connection.controls.mode.value === 'local';
    if (!this.approval.value || (!local && !this.testId) || !this.testedConnection || this.busy() || this.blocked() || this.admin.invalid) return;
    this.busy.set(true);
    const values = this.admin.getRawValue();
    try {
      const admin = { email: setupTrim(values.email), display_name: setupTrim(values.display_name), password: values.password, role: 'admin', reason: setupTrim(values.reason) };
      const result = await firstValueFrom(this.http.post<{ state: string }>(local ? '/api/v1/setup/local-install' : '/api/v1/setup/install', local ? {
        local: this.testedConnection, organization_timezone: setupTrim(values.timezone), admin,
      } : { connection: this.testedConnection, test_id: this.testId, organization_timezone: setupTrim(values.timezone), admin }, this.options()));
      if (result.state !== 'sealed') throw new HttpErrorResponse({ status: 503, error: { code: 'SETUP_RECOVERY_REQUIRED' } });
      this.session.backendMode.set('runtime'); this.clear(); this.blocked.set(true); await this.router.navigateByUrl('/login', { replaceUrl: true });
    } catch (error) { await this.fail(error); }
    finally { this.busy.set(false); }
  }
  private async fail(error: unknown): Promise<void> {
    this.issue.set(problem(error));
    if (error instanceof HttpErrorResponse && [400, 422].includes(error.status)) {
      this.markValidationFields(error);
      this.issue.set({ ...problem(error), message: 'Revisa los campos senalados y sus requisitos. Los valores se conservaron para que puedas corregirlos.' });
      this.blocked.set(false);
      return;
    }
    if (!(error instanceof HttpErrorResponse) || error.status >= 500) {
      this.clear();
      this.blocked.set(true);
    }
    const code = error instanceof HttpErrorResponse ? error.error?.code : '';
    if (code === 'SETUP_CAPABILITY_INVALID') {
      this.session.backendMode.set('setup'); this.clear(); this.blocked.set(false); this.advance(0);
      return;
    }
    if (['SETUP_SEALED', 'SETUP_BUSY', 'SETUP_EXISTING_STATE', 'SETUP_DATABASE_NOT_EMPTY', 'SETUP_RECOVERY_REQUIRED', 'SETUP_LOCAL_EXISTING_STATE', 'SETUP_LOCAL_RECOVERY_REQUIRED'].includes(code)) {
      this.clear(); this.blocked.set(true);
      if (code === 'SETUP_SEALED') {
        try { if (await this.session.checkBackendMode(true) === 'runtime') await this.router.navigateByUrl('/login', { replaceUrl: true }); }
        catch { this.session.backendMode.set('setup'); }
      }
    }
  }
  private advance(index: number): void {
    this.step.set(index);
    afterNextRender(() => { const wizard = this.wizard(); if (wizard && !this.blocked()) wizard.selectedIndex = index; }, { injector: this.injector });
  }
  private clear(): void { this.code = ''; this.testId = ''; this.testedConnection = null; this.pairing.reset(); this.connection.reset(); this.admin.reset(); this.approval.reset(); }
  ngOnDestroy(): void { this.subscription.unsubscribe(); this.modeSubscription.unsubscribe(); this.clear(); }
}