import { Row } from '../core/api';

const labels: Record<string, string> = {
  annual: 'Anual', semiannual: 'Semestral', quarterly: 'Trimestral', monthly: 'Mensual', custom: 'Personalizado',
  draft: 'Borrador', final: 'Final', active: 'Activo', closed: 'Cerrado', open: 'Abierta', blocked: 'Bloqueada', completed: 'Completada',
  pending: 'Pendiente', on_time: 'A tiempo', late: 'Con retraso', overdue: 'Vencida',
  approved: 'Aprobada', rejected: 'Rechazada', cancelled: 'Cancelada', succeeded: 'Correcta', failed: 'Fallida',
  local_storage: 'Almacenamiento privado local', windows_defender: 'Windows Defender', clamav: 'ClamAV', structural_only: 'Solo formato, sin antivirus',
  VERIFIED: 'Verificado', verified: 'Verificado', PASSED: 'Prueba aprobada', passed: 'Prueba aprobada', FAILED: 'Prueba fallida',
  backup: 'Copias de seguridad', jwt_signing: 'Firma de acceso', csrf: 'Proteccion de la sesion', health_monitor: 'Supervision de salud',
  organization: 'Toda la organizacion', department: 'Departamento', azure_blob: 'Azure Blob', s3: 'Almacenamiento S3 compatible',
  admin: 'Administrador', gerente: 'Gerente', lider: 'Lider', colaborador: 'Colaborador',
  success: 'Correcto', denied: 'Denegado', error: 'Error', running: 'En curso',
  task: 'Tarea', tasks: 'Tareas', subtask: 'Subtarea', subtasks: 'Subtareas', plan: 'Plan', annual_plans: 'Planes', objective: 'Objetivo', objectives: 'Objetivos', comment: 'Comentario', comments: 'Comentarios',
  personal: 'Personal', low: 'Baja', medium: 'Media', high: 'Alta', critical: 'Critica', internal: 'Interno', external: 'Externo', resource: 'Recursos', decision: 'Decision',
  oidc: 'Acceso institucional OpenID', saml: 'Acceso institucional SAML', ldap: 'Directorio institucional', github: 'GitHub', gitlab: 'GitLab', outgoing_webhook: 'Avisos a otro servicio',
  sso: 'Acceso institucional', devops: 'Vinculos con proyectos de desarrollo', api_keys: 'Claves de servicio', outgoing_webhooks: 'Avisos externos', integrations: 'Integraciones',
  timeline: 'Linea de tiempo', kanban: 'Tablero de tareas', analytics: 'Analitica', evaluations: 'Evaluaciones', exports: 'Exportaciones', imports: 'Importaciones', executive_reports: 'Reportes ejecutivos', advanced_operations: 'Operaciones avanzadas',
  dependencies: 'Dependencias', impediments: 'Impedimentos', custom_fields: 'Campos personalizados', tags: 'Etiquetas', templates: 'Plantillas', recurrence: 'Repeticiones', search: 'Busqueda', saved_views: 'Vistas guardadas', notifications: 'Notificaciones', feeds: 'Calendarios personales',
  due_date_requests: 'Solicitudes de cambio de fecha', calendar: 'Calendario laboral', email_notifications: 'Avisos por correo', corporate_messaging: 'Mensajeria corporativa', calendar_feeds: 'Calendarios personales',
  'tasks:read': 'Consultar tareas', 'tasks:create': 'Crear tareas', 'tasks:update_metadata': 'Actualizar datos de tareas', 'subtasks:create': 'Crear subtareas', 'notifications:dispatch': 'Enviar notificaciones',
  queued: 'En espera', delivering: 'Enviando', retry_wait: 'Esperando reintento', retrying: 'Reintentando', delivered: 'Entregada', dead_letter: 'Sin entrega tras los intentos permitidos', paused: 'Pausada', revoked: 'Revocada', issued: 'Emitida', ready: 'Disponible',
  uploaded: 'Archivo analizado', previewed: 'Simulacion completada', committed: 'Lote confirmado', expired: 'Vencido', processing: 'Procesando', restore_verify: 'Verificacion de restauracion',
  dependency_changed: 'Cambio de dependencia', impediment_changed: 'Cambio de impedimento', comment_changed: 'Cambio de comentario', recurrence_generated: 'Trabajo generado por repeticion',
  assignment: 'Asignacion de tarea', upcoming_due: 'Compromiso proximo', due_date_request: 'Solicitud de cambio de fecha', due_date_decision: 'Decision de cambio de fecha', evaluation_finalized: 'Evaluacion finalizada',
  task_created: 'Tarea creada', task_updated: 'Tarea actualizada', stage_changed: 'Cambio de etapa', assignee_changed: 'Cambio de responsable', schedule_changed: 'Cambio de inicio', start_date_changed: 'Cambio de inicio', due_date_changed: 'Cambio de compromiso',
  task_cancelled:'Tarea anulada',subtask_cancelled:'Subtarea anulada',plan_cancelled:'Plan anulado',objective_cancelled:'Objetivo anulado',
  evaluation_task_cancelled:'Tarea anulada retirada del borrador de evaluacion',
  subtask_created: 'Subtarea creada', subtask_updated: 'Subtarea actualizada', subtask_completed: 'Subtarea completada', evidence_uploaded: 'Evidencia adjunta', administration_changed: 'Cambio administrativo', metadata_changed: 'Cambio de campos y etiquetas',
  assignment_changed: 'Cambio de responsable', subtask_due_date_changed: 'Cambio de compromiso de subtarea', subtask_schedule_changed: 'Cambio de inicio de subtarea', evidence_added: 'Evidencia adjunta',
  user: 'Persona', users: 'Usuarios', department_record: 'Departamento', departments: 'Departamentos', workflow_stages: 'Etapas', workflow_transitions: 'Transiciones', priorities: 'Prioridades', horizon_types: 'Horizontes', system_settings: 'Parametros',
  text: 'Texto', number: 'Numero', boolean: 'Si o no', date: 'Fecha', select: 'Opcion', multi_select: 'Varias opciones', url: 'Direccion web', inherit: 'Conservar calendario general', replace: 'Sustituir calendario general',
  all: 'Todos', natural: 'Dias naturales', business: 'Dias laborales',
  sending: 'Enviando', none: 'Sin credencial adicional', client_secret_basic: 'Credencial del cliente en cabecera', client_secret_post: 'Credencial del cliente en la solicitud',
  ldaps: 'Directorio con conexion cifrada', starttls: 'Directorio con cifrado al conectar', uid: 'Nombre de usuario', sAMAccountName: 'Cuenta de dominio', userPrincipalName: 'Cuenta institucional completa', entryUUID: 'Identificador estable del directorio', objectGUID: 'Identificador estable de la cuenta',
  unrestricted: 'Sin restriccion de red adicional', cidr: 'Solo redes aprobadas', new: 'Nuevo registro', disable: 'Desactivar', change: 'Modificar', remove: 'Retirar',
  path: 'Direccion con ruta', virtual_hosted: 'Direccion con subdominio', shared_key: 'Clave compartida', displayName: 'Nombre completo', title: 'Cargo',
  memberOf: 'Pertenencia a grupos', departmentNumber: 'Numero de departamento', employeeType: 'Tipo de colaboracion', ou: 'Unidad de organizacion', mail: 'Correo', givenName: 'Nombre', sn: 'Apellidos',
  custom_field_changed: 'Cambio de campo personalizado', custom_field_option_changed: 'Cambio de opcion de campo', tag_changed: 'Cambio de etiqueta', principal_changed: 'Cambio de cuenta de servicio',
  external_link_created: 'Vinculo externo registrado', external_link_deactivated: 'Vinculo externo desactivado', recurrence_changed: 'Cambio de repeticion', recurrence_finished: 'Repeticion finalizada', recurrence_run: 'Ejecucion de repeticion', recurrence_started: 'Repeticion iniciada',
  saved_view_changed: 'Cambio de vista guardada', template_changed: 'Cambio de plantilla', webhook_replayed: 'Reenvio de aviso solicitado', webhook_subscription_changed: 'Cambio de suscripcion de avisos',
  human: 'Persona', service: 'Cuenta de servicio', anonymous: 'Sin identificar', session: 'Sesion', workflow: 'Grafo de etapas',
  bootstrap_admin: 'Administrador inicial registrado', login_success: 'Inicio de sesion correcto', login_failed: 'Inicio de sesion fallido', session_refreshed: 'Sesion renovada', refresh_reuse: 'Reutilizacion de credencial de sesion detectada', logout: 'Cierre de sesion', password_changed: 'Contrasena cambiada', security_denied: 'Acceso denegado por seguridad',
  export_requested: 'Exportacion solicitada', export_prepared: 'Exportacion preparada', export_failed: 'Exportacion fallida', export_denied: 'Exportacion denegada',
  service_authenticated: 'Cuenta de servicio autenticada', federation_started: 'Acceso institucional iniciado', federation_verified: 'Acceso institucional verificado', federation_failed: 'Acceso institucional fallido', federation_consumed: 'Acceso institucional completado',
  external_identity_provisioned: 'Identidad institucional registrada', external_identity_revoked: 'Identidad institucional revocada', external_identity_bound: 'Identidad institucional vinculada', external_identity_authenticated: 'Identidad institucional autenticada',
  f12_job_created: 'Trabajo de operacion registrado', f12_job_updated: 'Trabajo de operacion actualizado', import_created: 'Importacion registrada', import_previewed: 'Importacion simulada', import_committed: 'Importacion confirmada', import_expired: 'Importacion vencida',
  executive_report_created: 'Reporte ejecutivo preparado', executive_report_downloaded: 'Reporte ejecutivo descargado', executive_report_failed: 'Reporte ejecutivo fallido', operation_requested: 'Operacion solicitada', operation_completed: 'Operacion completada', retention_policy_changed: 'Politica de retencion cambiada', operations_agent_changed: 'Agente de operaciones cambiado',
  evidence_download_requested: 'Descarga de evidencia solicitada', file_validation_rejected: 'Validacion de archivo rechazada',
  feature_flags: 'Modulos', security_policies: 'Politicas de seguridad', organization_profiles: 'Identidad visual', calendar_configs: 'Calendarios laborales', calendar_holidays: 'Dias no laborables', deployment_instances: 'Instalaciones', integration_configs: 'Conectores',
  service_principals: 'Cuentas de servicio', custom_field_definitions: 'Campos personalizados', custom_field_options: 'Opciones de campos', template_versions: 'Versiones de plantilla', recurrence_schedules: 'Programaciones de repeticion', job_runs: 'Trabajos de operacion',
  external_identities: 'Identidades institucionales', sso_transactions: 'Solicitudes de acceso institucional', webhook_subscriptions: 'Suscripciones de avisos', webhook_deliveries: 'Entregas de avisos', task_external_links: 'Vinculos externos de tareas',
  import_jobs: 'Lotes de importacion', export_jobs: 'Trabajos de exportacion', backup_records: 'Copias de seguridad registradas', retention_policies: 'Politicas de retencion', operations_agent_configs: 'Agentes de operaciones', evidence_files: 'Archivos de evidencia',
};
export const label = (value: unknown): string => labels[String(value)] ?? String(value ?? 'Sin datos');
export const codeLabel = (value: unknown): string => labels[String(value)] ?? (value == null || value === '' ? 'Sin datos' : 'Sin clasificar');
export const isTechnicalId = (value: unknown): boolean => typeof value === 'string' && /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(value);
export function auditPresentation(key: string, value: unknown): string {
  if (key === 'changed_keys' || key === 'key') {
    const translated = fieldLabel(String(value));
    return translated === 'Dato adicional' ? 'Campo no reconocido' : translated;
  }
  const translated = codeLabel(value);
  return translated === 'Sin clasificar' ? ({ event_type:'Evento no reconocido',entity_type:'Recurso no reconocido',command:'Operacion no reconocida',actor_kind:'Tipo de actor no reconocido',code:'Codigo registrado para soporte' } as Record<string,string>)[key] ?? 'Valor no reconocido' : translated;
}
export function auditActor(row: Row): string {
  if (row['actor_kind'] === 'service' || row['actor_service_id']) return reference(row,'actor_service_id','Cuenta de servicio no disponible');
  if (row['actor_id']) return reference(row,'actor_id','Persona no disponible');
  return 'Sin identificar';
}
const moduleDescriptions: Record<string, [string, string]> = {
  subtasks: ['Ejecucion', 'Actividades y compromisos dentro de una tarea.'],
  due_date_requests: ['Ejecucion', 'Solicitudes y decisiones sobre fechas de compromiso.'],
  kanban: ['Ejecucion', 'Tareas organizadas por etapa de trabajo.'],
  timeline: ['Ejecucion', 'Fechas de inicio, compromisos y cierres.'],
  calendar: ['Ejecucion', 'Jornadas laborales y dias no laborables.'],
  dependencies: ['Colaboracion', 'Relaciones entre tareas predecesoras y sucesoras.'],
  impediments: ['Colaboracion', 'Obstaculos, responsables y resoluciones.'],
  comments: ['Colaboracion', 'Conversaciones y menciones por recurso.'],
  tags: ['Colaboracion', 'Etiquetas de organizacion del trabajo.'],
  custom_fields: ['Colaboracion', 'Datos adicionales de planes, objetivos y tareas.'],
  templates: ['Colaboracion', 'Estructuras de trabajo reutilizables y versionadas.'],
  recurrence: ['Colaboracion', 'Programaciones de trabajo repetitivo.'],
  search: ['Colaboracion', 'Busqueda de recursos dentro del alcance autorizado.'],
  saved_views: ['Colaboracion', 'Consultas y filtros guardados.'],
  analytics: ['Analisis y evaluacion', 'Avance y puntualidad del trabajo.'],
  evaluations: ['Analisis y evaluacion', 'Evaluaciones departamentales y cortes finales.'],
  exports: ['Analisis y evaluacion', 'Exportaciones de datos autorizados.'],
  executive_reports: ['Analisis y evaluacion', 'Reportes ejecutivos PDF y hojas de calculo.'],
  notifications: ['Comunicaciones', 'Bandeja, preferencias y reglas de avisos.'],
  email_notifications: ['Comunicaciones', 'Entrega de avisos por correo institucional.'],
  corporate_messaging: ['Comunicaciones', 'Avisos mediante canales de mensajeria aprobados.'],
  calendar_feeds: ['Comunicaciones', 'Suscripciones personales a fechas de trabajo.'],
  integrations: ['Integraciones', 'Conexiones con servicios externos aprobados.'],
  devops: ['Integraciones', 'Vinculos de tareas con proyectos GitHub y GitLab.'],
  outgoing_webhooks: ['Integraciones', 'Eventos firmados para servicios externos.'],
  imports: ['Integraciones', 'Lotes CSV y hojas de calculo con validacion previa.'],
  sso: ['Seguridad y administracion', 'Acceso mediante identidad institucional.'],
  api_keys: ['Seguridad y administracion', 'Credenciales de servicio con permisos acotados.'],
  advanced_operations: ['Seguridad y administracion', 'Salud, respaldos y politicas de retencion.'],
};
export const modulePresentation = (code: unknown): { name: string; category: string; description: string } => {
  const entry = moduleDescriptions[String(code)];
  return { name: entry ? codeLabel(code) : 'Modulo no reconocido', category: entry?.[0] ?? 'Otros modulos', description: entry?.[1] ?? 'Descripcion no disponible.' };
};
export function reference(row: Row, key: string, fallback = 'Nombre no disponible', value: unknown = row[key]): string {
  const prefix = key.replace(/_(ids?|code)$/, '');
  const entity = row[prefix];
  const nested = entity && typeof entity === 'object' && !Array.isArray(entity) ? entity as Row : {};
  const index = Array.isArray(row[key]) ? (row[key] as unknown[]).indexOf(value) : -1;
  const pluralNames = row[prefix + '_names'];
  for (const name of [index >= 0 && Array.isArray(pluralNames) ? pluralNames[index] : null, row[prefix + '_name'], row[prefix + '_title'], row[prefix + '_label'], nested['display_name'], nested['title'], nested['name']]) {
    if (typeof name === 'string' && name.trim() && !isTechnicalId(name) && name !== value) return name;
  }
  return fallback;
}
const fieldLabels: Record<string, string> = {
  root: 'Carpeta privada', timeout: 'Tiempo de espera (segundos)', port: 'Puerto del servicio',
  'primary-dark': 'Color principal oscuro', 'primary-tint': 'Fondo del color principal', primary: 'Color principal', secondary: 'Color secundario',
  'on-primary': 'Texto sobre el color principal', 'on-secondary': 'Texto sobre el color secundario', accent: 'Acento',
  scope_kind: 'Alcance', provider: 'Proveedor', purpose: 'Proposito', kind: 'Tipo', status: 'Estado', state: 'Estado',
  tertiary: 'Color de apoyo', background: 'Fondo general', surface: 'Fondo de contenido', 'surface-secondary': 'Fondo secundario', border: 'Bordes', text: 'Texto principal', 'text-secondary': 'Texto secundario',
  success: 'Confirmaciones', 'in-progress': 'Trabajo en curso', 'series-contrast': 'Series de graficas', warning: 'Advertencias', danger: 'Errores y alertas', 'on-warning': 'Texto sobre advertencias', focus: 'Foco de teclado',
  title: 'Titulo', description: 'Descripcion', start_date: 'Fecha de inicio', due_date: 'Compromiso', horizon_type: 'Horizonte',
  cancelled_at:'Fecha de anulacion',cancelled_by:'Anulado por',cancel_reason:'Motivo de anulacion',can_change_department:'Departamento editable',
  annual_plan_id: 'Plan', objective_id: 'Objetivo', department_id: 'Departamento', assignee_id: 'Responsable', priority_id: 'Prioridad', task_id: 'Tarea', subtask_id: 'Subtarea', tag_ids: 'Etiquetas', custom_fields: 'Campos personalizados',
  created_by: 'Registrado por', assigned_by: 'Asignado por', actor_service_id: 'Cuenta de servicio', service_principal_id: 'Cuenta de servicio', mentioned_user_id: 'Persona mencionada',
  stage: 'Etapa', stage_code: 'Etapa', priority_code: 'Prioridad', stage_rules: 'Reglas de etapa', transition_id: 'Transicion', transition_version: 'Version de transicion', required_stage_ids: 'Etapas obligatorias',
  evidence_id: 'Evidencia', original_name: 'Nombre del archivo', media_type: 'Tipo de archivo', size_bytes: 'Tamano (bytes)', sha256: 'Huella SHA-256',
  scan_engine: 'Motor de validacion', scan_version: 'Version de validacion', scanned_at: 'Fecha de validacion',
  definition_id: 'Campo personalizado', field_id: 'Campo personalizado', option_id: 'Opcion', option_ids: 'Opciones', tag_id: 'Etiqueta',
  text_value: 'Texto', number_value: 'Numero', date_value: 'Fecha', boolean_value: 'Valor afirmativo',
  metadata: 'Campos y etiquetas', fields: 'Campos personalizados', options: 'Opciones',
  comment_id: 'Comentario', parent_comment_id: 'Comentario anterior', body: 'Contenido', annulled_at: 'Fecha de anulacion', annulment: 'Anulado', revision_no: 'Revision del comentario', current_revision: 'Revision vigente',
  predecessor_task_id: 'Tarea predecesora', successor_task_id: 'Tarea sucesora', impediment_id: 'Impedimento', severity: 'Gravedad', resolution: 'Resolucion', required_area: 'Area requerida', opened_at: 'Fecha de apertura', closed_at: 'Fecha de cierre',
  schedule_id: 'Programacion de repeticion', job_id: 'Ejecucion de repeticion', template_version_id: 'Version de plantilla', template_id: 'Plantilla', template_version: 'Version de plantilla',
  date_request_id: 'Solicitud de cambio de fecha', due_date_request_id: 'Solicitud de cambio de fecha', task_version_at_request: 'Version de tarea al solicitar', subtask_version_at_request: 'Version de subtarea al solicitar',
  id: 'Referencia de soporte', name: 'Nombre', display_name: 'Nombre de la persona', entity_type: 'Tipo de recurso', event_type: 'Evento', result_code: 'Resultado', error_code: 'Resultado', outcome: 'Resultado',
  owner_name: 'Titular', actor_name: 'Persona responsable', uploaded_by_name: 'Adjuntado por', author_name: 'Autor', parent_comment_title: 'Comentario anterior', predecessor_task_title: 'Tarea predecesora', successor_task_title: 'Tarea sucesora',
  owner_id: 'Titular', owner_user_id: 'Persona responsable', actor_id: 'Persona responsable', uploaded_by: 'Adjuntado por', author_id: 'Autor',
  scopes: 'Permisos', approved_scopes: 'Permisos aprobados', event_types: 'Eventos', config_revision: 'Revision de configuracion', tested_version: 'Revision probada',
  created_at: 'Creacion', updated_at: 'Actualizacion', expires_at: 'Vigencia', attempt_count: 'Intentos realizados', max_attempts: 'Intentos maximos', row_count: 'Filas', error_count: 'Errores',
  organization_name: 'Nombre institucional', organization_timezone: 'Zona horaria', evidence_max_bytes: 'Limite de archivo (bytes)', export_max_rows: 'Limite de exportacion (filas)',
  actor_kind: 'Tipo de actor', command: 'Operacion', changed_keys: 'Campos modificados', module: 'Modulo', enabled: 'Habilitado',
  validation_mode: 'Modo de validacion', risk_accepted: 'Riesgo aceptado', structural_only: 'Solo formato, sin antivirus',
  primary_name: 'Custodio titular', primary_contact: 'Contacto del titular', backup_name: 'Custodio suplente', backup_contact: 'Contacto del suplente',
  password_min_length: 'Longitud minima de contrasena', password_max_length: 'Longitud maxima de contrasena',
  department_ids: 'Departamentos autorizados', user_id: 'Persona', calendar_id: 'Calendario laboral', api_key_id: 'Clave de servicio',
  integration_id: 'Conector', integration_config_id: 'Conector', storage_config_id: 'Almacenamiento', transitions: 'Transiciones',
  external_identity_id: 'Identidad institucional', transaction_id: 'Solicitud de acceso institucional', subscription_id: 'Suscripcion de avisos', initiating_user_id: 'Persona que inicio la solicitud',
};
export const fieldLabel = (key: string): string => fieldLabels[key] ?? labels[key] ?? 'Dato adicional';
export const nested = (row: Row, key: string): Row => row[key] && typeof row[key] === 'object' && !Array.isArray(row[key]) ? row[key] as Row : {};
export function instant(value: unknown): string {
  if (typeof value !== 'string' || Number.isNaN(Date.parse(value))) return '—';
  return new Intl.DateTimeFormat('es-MX', { dateStyle: 'medium', timeStyle: 'short', timeZone: 'America/Mexico_City' }).format(new Date(value));
}
export const progress = (value: unknown): string => typeof value === 'number' ? value.toLocaleString('es-MX', { maximumFractionDigits: 2 }) + '%' : 'Sin datos';