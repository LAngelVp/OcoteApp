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
  'tasks:read': 'Consultar tareas', 'tasks:create': 'Crear tareas', 'tasks:update_metadata': 'Actualizar datos de tareas', 'subtasks:create': 'Crear subtareas', 'notifications:dispatch': 'Enviar notificaciones',
  queued: 'En espera', delivering: 'Enviando', retry_wait: 'Esperando reintento', retrying: 'Reintentando', delivered: 'Entregada', dead_letter: 'Sin entrega tras los intentos permitidos', paused: 'Pausada', revoked: 'Revocada', issued: 'Emitida', ready: 'Disponible',
  uploaded: 'Archivo analizado', previewed: 'Simulacion completada', committed: 'Lote confirmado', expired: 'Vencido', processing: 'Procesando', restore_verify: 'Verificacion de restauracion',
  dependency_changed: 'Cambio de dependencia', impediment_changed: 'Cambio de impedimento', comment_changed: 'Cambio de comentario', recurrence_generated: 'Trabajo generado por repeticion',
  assignment: 'Asignacion de tarea', upcoming_due: 'Compromiso proximo', due_date_request: 'Solicitud de cambio de fecha', due_date_decision: 'Decision de cambio de fecha', evaluation_finalized: 'Evaluacion finalizada',
  task_created: 'Tarea creada', task_updated: 'Tarea actualizada', stage_changed: 'Cambio de etapa', assignee_changed: 'Cambio de responsable', schedule_changed: 'Cambio de inicio', start_date_changed: 'Cambio de inicio', due_date_changed: 'Cambio de compromiso',
  subtask_created: 'Subtarea creada', subtask_updated: 'Subtarea actualizada', subtask_completed: 'Subtarea completada', evidence_uploaded: 'Evidencia adjunta', administration_changed: 'Cambio administrativo', metadata_changed: 'Cambio de campos y etiquetas',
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
};
export const label = (value: unknown): string => labels[String(value)] ?? String(value ?? 'Sin datos');
export const codeLabel = (value: unknown): string => labels[String(value)] ?? (value == null || value === '' ? 'Sin datos' : 'Sin clasificar');
export const isTechnicalId = (value: unknown): boolean => typeof value === 'string' && /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(value);
export function reference(row: Row, key: string, fallback = 'Nombre no disponible'): string {
  const prefix = key.replace(/_id$/, '');
  const entity = row[prefix];
  const nested = entity && typeof entity === 'object' && !Array.isArray(entity) ? entity as Row : {};
  for (const value of [row[prefix + '_name'], row[prefix + '_title'], row[prefix + '_label'], nested['display_name'], nested['title'], nested['name']]) {
    if (typeof value === 'string' && value.trim() && !isTechnicalId(value) && value !== row[key]) return value;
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
  annual_plan_id: 'Plan', objective_id: 'Objetivo', department_id: 'Departamento', assignee_id: 'Responsable', priority_id: 'Prioridad', task_id: 'Tarea', subtask_id: 'Subtarea', tag_ids: 'Etiquetas', custom_fields: 'Campos personalizados',
  id: 'Referencia de soporte', name: 'Nombre', display_name: 'Nombre de la persona', entity_type: 'Tipo de recurso', event_type: 'Evento', result_code: 'Resultado', error_code: 'Resultado', outcome: 'Resultado',
  owner_name: 'Titular', actor_name: 'Persona responsable', uploaded_by_name: 'Adjuntado por', author_name: 'Autor', parent_comment_title: 'Comentario anterior', predecessor_task_title: 'Tarea predecesora', successor_task_title: 'Tarea sucesora',
  owner_id: 'Titular', owner_user_id: 'Persona responsable', actor_id: 'Persona responsable', uploaded_by: 'Adjuntado por', author_id: 'Autor',
  scopes: 'Permisos', approved_scopes: 'Permisos aprobados', event_types: 'Eventos', config_revision: 'Revision de configuracion', tested_version: 'Revision probada',
  created_at: 'Creacion', updated_at: 'Actualizacion', expires_at: 'Vigencia', attempt_count: 'Intentos realizados', max_attempts: 'Intentos maximos', row_count: 'Filas', error_count: 'Errores',
  organization_name: 'Nombre institucional', organization_timezone: 'Zona horaria', evidence_max_bytes: 'Limite de archivo (bytes)', export_max_rows: 'Limite de exportacion (filas)',
};
export const fieldLabel = (key: string): string => fieldLabels[key] ?? labels[key] ?? 'Dato adicional';
export const nested = (row: Row, key: string): Row => row[key] && typeof row[key] === 'object' && !Array.isArray(row[key]) ? row[key] as Row : {};
export function instant(value: unknown): string {
  if (typeof value !== 'string' || Number.isNaN(Date.parse(value))) return '—';
  return new Intl.DateTimeFormat('es-MX', { dateStyle: 'medium', timeStyle: 'short', timeZone: 'America/Mexico_City' }).format(new Date(value));
}
export const progress = (value: unknown): string => typeof value === 'number' ? value.toLocaleString('es-MX', { maximumFractionDigits: 2 }) + '%' : 'Sin datos';