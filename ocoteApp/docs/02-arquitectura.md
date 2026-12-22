# OCOTE: arquitectura y modelo de datos

### Descripcion De Subtarea0017 (2026-12-21)

`subtasks.description TEXT NOT NULL DEFAULT ''` y `CHECK (length(description) <= 10000)`.
0017 posterior a0016; solo DDL aditivo, sin DML, permisos nuevos ni historia reescrita.
No se ejecuta en esta pasada. La lectura `subtask_view` combina el estado de las columnas
con puntualidad calculada. `change_subtask` comprueba rol, alcance, estado y versiones;
al actualizar solo asigna la descripcion si fue enviada. El alta y los cambios de pasos
se auditan en la misma transaccion que el historial de subtarea y las versiones padre/hija.

Editor y visor compartidos, sin HTML libre ni dependencias nuevas. El modal usa la fila
ya autorizada de la pagina, no un permiso o endpoint adicional. El comparador conserva
las columnas y filas historicas; al agregar la columna comprueba tipo/default/no nulo
y valor vacio de las subtareas anteriores, sin excluir la descripcion en futuros no-op.
[Ensayo0017](05-paquetizacion-instalacion-y-actualizaciones.md#27-ensayo-de-subtareas0017-2026-12-21).

### Tareas0016 Y Exigencia Efectiva (2026-12-21)

[Acta58](03-estado-actual-y-roadmap.md#58-evidencia-obligatoria-por-tarea0016-2026-12-21)
gobierna head20261221_0016 despues de0015: ADD COLUMN tasks.requires_evidence BOOLEAN
DEFAULT false NOT NULL, sin nueva tabla/GRANT/backfill UPDATE/historial reescrito.
Downgrade bloqueado. El default constante de PostgreSQL conserva las filas anteriores
con valor efectivo false y sin ejecutar comandos de edicion/versionado de tareas.

El modelo y TaskCreate/TaskUpdate publican el booleano; TaskUpdate distingue campo
omitido de false explicito. state/task_view conserva la misma lectura para detalle,
lista y Kanban. operations.change_task controla rol/alcance, locks de padres/tarea,
open_task y expected_version antes de cambiar el flag. history incluye antes/despues
y administrative_event reutiliza el evento auditable cerrado administration_changed.

La regla stage.requires_evidence OR (task.requires_evidence AND kind="completed")
solo aumenta la exigencia en cierre. available verifica pertenencia/alcance/anulacion/
integridad de las evidencias seleccionadas. El progreso, originales y reglas de
subtareas/dependencias/campos obligatorios conservan sus controles anteriores.
Angular reutiliza Editor/Field check/ayuda contextual y el modal de evidencias.

Entrega exige16 revisiones y readiness0016;0015 no esta lista para ese runtime.
delivery_support conserva el comparador historico y agrega una guarda limitada:
columna nueva boolean/NO/default false y tareas antiguas false. Cualquier otro valor
o cambio historico falla; un no-op0016 conserva flags true ya existentes. No se
relajan compare_release_snapshot, catalogos, ACL, grants, firma o cercos de reapertura.
PG1 preparado incluye restore cifrado0015, upgrade/no-op y un segundo dump cifrado0016
restaurado en otra UUID para comparar el esquema resultante real. No ejecutado;
la compilacion offline del DDL no homologa pg_restore en PostgreSQL18.4 por si sola.

### Catalogo0015 Y Validacion De Documentos (2026-12-21)

[Acta57](03-estado-actual-y-roadmap.md#57-catalogo-ampliado-de-evidencias0015-2026-12-21)
gobierna nueva head20261221_0015/0014, que permanece inmutable. Sin tablas/columnas,
GRANT ni cambios a filas existentes: CHECK de system_settings/evidence_files/
object_storage admite21 codigos/MIME, no vacios y sin duplicados por guardas0014.
Techo10485760 y base pdf/png/jpeg intactos. Entrega exige quince revisiones.

core.evidence centraliza CATALOG/GROUPS, MIME canonico y guardas validate_zip_entries
reutilizadas por OOXML/ODF. Pillow ya fijado13.0.0 verifica imagenes con limites
por dimension/cuadro/total. Datos de texto se validan UTF-8; JSON con parser estandar,
XML con defusedxml sin DTD, RTF con controles basicos/no objetos activos; YAML no
se interpreta. ODF exige mimetype/manifiesto/content/body y no scripts/macros.
Proveedor activo sigue escaneando publish; fail-closed de storage/antivirus intacto.

Politica administrativa y ObjectConfig comparten21 opciones unicas; lectura agrega
category para presentacion ordenada sin ampliar permisos. Metadata efectiva e
interseccion/tamano siguen centralizadas. Descarga Response/FileResponse conserva
Content-Disposition attachment y explicita X-Content-Type-Options nosniff.
No HTML ni SVG en catalogo y ninguna renderizacion de evidencia documental en SPA.

PG1 opt-in0014->0015 reutiliza dump cifrado/restore UUID/no-op/catalogos vivos/ACL/
seguridad/preservacion y limpieza; preparado/no ejecutado. Esquema real pendiente
de ese ensayo antes de empaquetar, sin reescribir0014 ni el payload rc30 firmado.

### Evidencias0014: Catalogo Y Limites Efectivos (2026-12-21)

[Acta56](03-estado-actual-y-roadmap.md#56-politica-curada-de-evidencias0014-2026-12-21)
gobierna0014/20261221_0013. Head de codigo20261221_0014; no nueva tabla ni permiso SQL.
system_settings admite evidence_allowed_types JSONB no vacio/curado/sin duplicados;
INSERT ON CONFLICT DO NOTHING agrega solo PDF/PNG/JPEG, conservando ajustes existentes.
CHECK de evidence_files.media_type admite ocho MIME canonicos, con10485760 bytes intacto.
CHECK de object_storage admite hasta ocho MIME curados; trigger verifica duplicados.
Resto de restricciones de seguridad/forma, historia y privilegios se preserva.

core.evidence centraliza catalogo, firma/OOXML seguro/UTF-8 y policy_metadata.
services.evidence conserva contexto/roles/version, obtiene destino activo y valida
tipos/interseccion/tamano antes de publish/escaneo. GET evidence muestra esa misma
politica efectiva; metadata ausente o interseccion vacia nunca habilita cargas.
GET/PUT /admin/evidence-policy solo Administrator; reautenticacion y locks ordenados
de los dos system_settings preceden version/flush/auditoria atomica. GET settings
historico sigue mostrando sus cuatro ajustes; no duplica tamano ni politica en proveedores.

Delivery exige catorce revisiones. Comparador conserva normalizacion estricta de indices
heredados0012 y compara catalogos vivos; preservacion admite exclusivamente la fila
base nueva version1/updated_byNULL cuando antes no existia. Ninguna otra fila anterior
puede cambiar. Las migraciones aplicadas y helpers historicos no se editan.
Ensayo PG1 UUID0013->0014/no-op/restore cifrado preparado y no ejecutado; no inferir
compatibilidad SQL real de AST, mocks o compilacion Angular.

### Nucleo0013: Estado De Anulacion Y Proyecciones Activas (2026-12-21)

[Acta53](03-estado-actual-y-roadmap.md#53-anulacion-canonica0013-y-subtareas-propias-2026-12-21)
gobierna este incremento autorizado. Head de codigo20261221_0013 sobre0012;
0001-0012 permanecen intactas. No describe una migracion ejecutada en ocoteAppDatabase.

- Mix-in ORM Cancellable y tres columnas aditivas en annual_plans/objectives/tasks/subtasks:
  cancelled_at TIMESTAMPTZ, cancelled_by UUID FK users RESTRICT, cancel_reason TEXT.
  CHECK exige tupla nula o completa y motivo10..2000; indices parciales de filas activas.
- protect_f3_core conserva DELETE prohibido, version+1, originales/creador/padres y
  trabajo completado inmutables; solo permite departamento de objetivo sin tareas.
  Registros anulados no admiten nueva mutacion. Guardas nuevas serializan padre,
  descendientes, evaluaciones y actor; trigger diferido exige audit_events y, para
  tarea/subtarea, historial dedicado. ck_f13_history_type incluye dos eventos nuevos.
- scope de operaciones excluye anulacion propia y de ancestros, sin ampliar RBAC.
  Conteos directos de subtareas en listados/Detalle/Analitica y Timeline excluyen
  anuladas. Busqueda/indicadores reutilizan alcance canonico. Predecesora anulada
  no bloquea cierre; impedimentos abiertos conservan su guarda.
- Comandos de baja adquieren contexto, comprueban expected_version y motivo, anexan
  auditoria/historial y flush transaccional. Subtarea aumenta tambien version del padre.
  Tarea anulada retira su item de snapshots draft mediante replace_items ya existente,
  recompone solo metricas del conjunto retenido y audita version del draft; no cambia
  finales, periodos, evaluador ni snapshots de otras tareas. Sin DELETE nuevo a runtime.
- HEAD de instalacion/paquete es0013; verificador exige trece revisiones. Fuentes
  compatibles0011/0012/0013 no son permiso para ejecutar un upgrade. No generar EXE,
  aplicar origen ni arrancar runtime nuevo contra0012 sin migracion aprobada.
- PG1 preparado es opt-in: OCOTE_RUN_PG_TESTS=1 y OCOTE_F13_TEST_DSN explicito de base
  nueva ocote_f2_test_UUID/loopback/ocote_migrador. Rechaza tablas previas y origen;
  migra0012->0013/no-op dentro del destino aislado y revierte fixtures. No crea/elimina
  bases ni obtiene credenciales de chat. Ejecucion y limpieza del destino requieren
  autorizacion posterior; con PG0 no ejecuta fixtures ni SQL.

Las capas Angular/backend/BD y confianza TLS existentes se preservan. El driver visual
nuevo solo usa preview8475/perfil temporal/API interceptada y esta pendiente; no es
un servidor operativo ni acredita AA/360px por las capturas parciales.

### Arquitectura Vigente Y Fronteras De Confianza (2026-12-01)

En palabras sencillas: Angular21 presenta las pantallas, Python3.13.12 aplica reglas/permisos y PostgreSQL18 guarda los datos. El escritorio abre esa misma aplicacion, no una segunda base ni un backend duplicado. [Acta33](03-estado-actual-y-roadmap.md#33-migracion-controlada-a-python31312-2026-12-01) gobierna el runtime; [entrega17](05-paquetizacion-instalacion-y-actualizaciones.md#17-entrega-vigente-con-python31312-2026-12-01) gobierna empaquetado/rutas actuales. Los bloques fechados anteriores conservan evidencia y contratos de su incremento, con312 sustituido como requisito operativo.

**Runtime:** >=3.13,<3.14 en pyproject y Ruff py313; herramientas/builder/scripts externos comprueban CPython3.13.12 x64 exacto.60 pins originales/lock con hashes Windows313, sin deps nuevas. Compilador del lock aislado3.13.12/pip25.3 por incompatibilidad pip-tools7.5.2/pip26.3, no parchear dependencias. Linux/nube y otros parches requieren validacion propia.

**Cadena de confianza:** firma Ed25519/ancla publica aprobada, manifest/arbol y target se verifican antes de extraer/importar aplicacion. Web exige Python/cryptography confiables previos y guarda cada version en C:/OCOTE/versions/hash/release, con perfil/estado/TLS fuera de esa version. Desktop incluye Python/Tk/wheels en el bundle aprobado; no necesita Python previo ni descarga al abrir el icono. Runtime/inventario ocote-python313-tk-v1/python313.dll y parche exacto; no mezclar312 ni reutilizar rc2 como313. Firma del ZIP no sustituye firma/procedencia del EXE.

**Permisos Windows:** mkdir(mode=0o700) en313 puede crear OWNER RIGHTS (S-1-3-4). El verificador obtiene propietario real y DACL; admite esa ACE solo si el propietario coincide con el SID actual. SYSTEM/Administradores conservados, propietario distinto/Everyone siguen rechazados. No reparacion de ACL ajenas ni relajacion para sortear fallos. Creacion privada de evidencias/TLS y pruebas nativas de rechazo conservadas.

**Negocio y esquema:** head de codigo20261130_0012, doce revisiones inmutables; ultimo origen conocido0011/72/12, sin consulta nueva. Campos de nombres son lecturas autorizadas aditivas, no endpoints/permisos ni cambios de escritura. Mantener sesiones/CSRF/Web Locks, control de version/409, roles SQL separados, boveda AEAD/DPAPI y preservacion de originales/historia/finales. Upgrade y paso312->313 requieren plan/restore aislado/aprobacion; una base no disponible nunca es virgen.

**Estado de verificacion:** PG0863/109 omitidas/13 advertencias,82 desktop incluidas y Ruff/pip aprobados en acta33. Insumos313/Tcl-Tk8.6.15/wheels/licencias preparados para piloto; ZIP313/EXE/host cliente/recuperacion/proveedores reales pendientes. Esta pasada solo alinea documentos; no acredita nuevos gates ni instala servicios.

### Bootstrap Desktop Y Raiz De Confianza Offline (2026-12-01)

[Contrato16](05-paquetizacion-instalacion-y-actualizaciones.md#16-instalador-desktop-autosuficiente-y-offline-2026-12-01) separa bootstrap confiable de aplicacion: el EXE aprobado distribuye CPython3.12/Tk, verificador criptografico y dependencias preinstaladas offline en release, sin modificar tools.delivery. Entrada -I -S -B valida inventario completo vinculado al ancla incluida; habilita solo la ruta necesaria del verificador, comprueba Ed25519/ZIP y despues site/aplicacion. La huella incluida detecta corrupcion, no reemplaza procedencia/firma independiente del EXE ni autentica al propio interprete frente a un atacante del mismo usuario. ZIP solo se extrae a version nueva privada o se reutiliza tras comparar su arbol exacto/recibo; Python/Tk/licencias/componentes y todos los archivos del runtime quedan en SBOM CycloneDX1.6/inventario. Setup desktop usa create_setup_app y RuntimeDispatch existentes, no CLI web setup ni CMD oculto; captura propiedad PG desde prepare y conserva cierre cooperativo. Estado/TLS fuera del release, Win32 DACL al crear, CA privada separada del servidor, consentimiento CurrentUser explicito y nueve rutas atomicas. No cambios de API/esquema/lock ni nuevas dependencias, no PG1/SQL real; ver [acta31](03-estado-actual-y-roadmap.md#31-bootstrap-e-instalador-desktop-offline-2026-12-01).

### Adaptador De Escritorio Sin Cambio De API (2026-11-30)

[Acta29](03-estado-actual-y-roadmap.md#29-escritorio-windows-aditivo-2026-11-30)/[arquitectura desktop](../desktop/README.md). El nuevo directorio desktop contiene shell Python estandar/Tk y host aislado; no mueve src ni backend ni incorpora Electron/WebView/dependencias nuevas. Configuracion por usuario LOCALAPPDATA/OCOTE/desktop-config.json; perfil/log/IPC privados en desktop. Mutex Windows evita duplicados; canal loopback autenticado solicita foco. Edge/Chrome App es un navegador con perfil propio, no motor de negocio ni control de permisos alterno. Host autentica Ed25519/arbol antes de importar paquete, reutiliza tools.delivery runtime y captura solo dentro del proceso los hijos nativos ocultos/ensure_started/uvicorn.run. STOP/EOF solicita should_exit; PG propio se apaga por pg_ctl con comprobaciones de identidad, no TerminateProcess ni borrado de PID. Runtime ajeno o reutilizado no se posee; Remote no administra servicios. No nuevo SQL, schema, API o protocolo de release. Local dedicado no debe convertirse implicitamente en servicio compartido persistente; usar supervisor/Remote para ese escenario. PWA omitida para preservar build web.

### Validadores De Archivos Y Head0012 (2026-11-30)

[Contrato13](05-paquetizacion-instalacion-y-actualizaciones.md#13-validacion-de-archivos-y-revision0012-2026-11-30)/[acta28](03-estado-actual-y-roadmap.md#28-validacion-de-archivos-y-revision0012-2026-11-30). Modulo core.file_validation separado de storage: ClamAV existente, WindowsDefender con Known Folders/ubicaciones fijas sin enlaces/argv cerrado/timeout/temporal ACL y StructuralOnly con validacion de formato. No PATH ni configuracion ejecutable libre; subprocess shell=False/salida descartada, errores sanitizados. Servicios seleccionan unico integration_config activo y probado; StructuralOnly exige configuration_revision de aceptacion y reautenticacion del admin, con auditoria append-only.0012 conserva expresiones anteriores de kind/config/scope por OR tipado, agrega unicidad de proveedor activo/local y amplifica scan_engine/scan_version para marcas ClamAV/WindowsDefender/StructuralOnly. Sin columnas/tablas nuevas ni reescritura de filas. Descargas/etapas mantienen hash, pertenencia y permisos; marcas por archivo no se reinterpretan al cambiar proveedor. Head0012 exige cadena completa de doce revisiones. Upgrade usa restore aislado autenticado como esquema esperado, compara datos con excepcion de ledger propio, no-op/ACL/catalogo/boveda/raiz y conserva mantenimiento. Metadata del backup sigue indicando fuente0011 cuando corresponde; el recibo autenticado vincula target0012 comprobado. No DDL/SQL real ejecutado en esta implementacion.

### PostgreSQL Portable: Aprovisionamiento Y Arranque (2026-11-27)

[Contrato12](05-paquetizacion-instalacion-y-actualizaciones.md#12-postgresql-portable-integrado-2026-11-27)/[acta27](03-estado-actual-y-roadmap.md#27-postgresql-portable-local-integrado-2026-11-27). Runtime bin/lib/share opt-in en postgres/ y datos separados bajo estado privado, nunca database/data del desarrollador. Inventario SHA256/Ed25519 cubre todo; CycloneDX agrega cada archivo portable como componente file identificado por contenido, no inventa version de proveedor ni sustituye SBOM/licencias del distribuidor. PortableLocal/LocalInstall fijan base/roles/loopback; servicio nuevo portable_postgres aprovisiona solo cluster virgen, pwfile O_EXCL privado/finally, SCRAM/UTF8, pg_ctl con logs privados sin PIPE, DDL tipado y superusuario solo en memoria de setup. Lock reentrante une preparacion con instalador existente0011; checkpoint local-failure/metadata bloquean reutilizacion, no eliminacion automatica. Metadata sin secretos y copia en bootstrap DPAPI identifican ruta/puerto/major; ensure_started comprueba version/PID/argv exacto/-D/imagen y lock de arranque antes de API/workers, sin SQL/admin/initdb en runtime. External sin metadata no entra al servicio local. Sin cambio de72 tablas/revisiones aplicadas ni alteracion de raiz/historia existentes; pruebas solo simuladas.

### Etapa2 Release Engineering Sin Cambio De Esquema (2026-11-27)

[Acta26](03-estado-actual-y-roadmap.md#26-etapa2-release-engineering-2026-11-27)/[runbook11](05-paquetizacion-instalacion-y-actualizaciones.md#11-etapa2-release-engineering-2026-11-27). Capa de entrega/operacion nueva, no modifica0011/72 tablas ni logica funcional. Delivery separa identidad de emisor Ed25519 de raiz de instancia AES-DPAPI y JWT RSA3072; nunca usar una como otra. Clave de firma fuera del repo con ACL, clave publica independiente/explicita, manifest cubre SBOM y todos los archivos; firma vincula SHA ZIP exacto y manifest canonico. Inventario1034 componentes deriva de locks con purl/hashes/SRI y alcance build+runtime, sin serial/timestamp aleatorio. Runtime distribuible anade fencing de maintenance en estado privado y cabeceras identidad/head/manifest solo en ready200; supervisor arranca en mantenimiento y el comando reopen sinSQL autentica recibo del upgrade con raiz local/HMAC, estado/marker/backup/artefacto y saludTLS antes de archivar marker. No relaja guardas del runtime local ni acepta recibos antiguos sin MAC. Workers se derivan por AST de funciones historicas con SHA de procedencia, no CLI de ensayo; solo runtime/grants/head0011/pasada acotada al ejecutarlos en cliente. Plantillas nativas Windows y logging rotativo son artefactos, no servicios instalados ni backup off-host acreditado. PG0/simulaciones/firma efimera aprobados, no SQL/PG1/nuevo estado BD verificado; F7 y sus evidencias permanecen inmutables. Vulnerabilidades moderadas/bajas sin remediar requieren decision de riesgo, no promover paquete como libre de avisos.

**F7 final cerrado local/sintetico, bootstrap y distribucion in-house (2026-11-27).** [Acta final](03-estado-actual-y-roadmap.md#cierre-local-del-bloque-final-f7-setup-y-distribucion-2026-11-27): revision03/huella69653b18 ejecuto paquete extraido/setup0011/72 tablas/no-op/admin/DPAPI/ledger/sellado-bloqueo y update cifrado/restore UUID/catalogo-ACL-seguridad-grants-boveda/preservacion,1/1/51.09s; PG1 completo802 aprobadas/sin fallos ni omisiones/1117.23s tambien repitio ese caso. Sin nueva revision/esquema ni cambios codigo durante gates. Job Object acotado a hijos nuevos, presupuesto TTL sin renovar/logs directos/limpieza sin FORCE de UUID propia y residual exacto aprobado acreditados en ejecucion; todos los sellos revocados/UUID0. Origen0011/72/12 terminales/snapshot de todas las filas/catalogo seguridad/instancia-raiz F12 intactos READ ONLY, sin apply o mantenimiento, PG15972/API18636/UI24780 conservados/salud200/200/403/TLS/8445 cerrado. Solo documentos se actualizan al cerrar, no se reescribe paquete probado;54 protegidos/0001-0011/locks/helpers/frontend intactos. Cierre local no homologa host cliente/nube/conectores/ClamAV/proveedores/custodia/off-host/firma; no mas operaciones administrativas por referencias historicas sin nueva decision/captura propia.

**F7 final: UUID completo aprobado, PG1 abortado por timeout; revision03 local (2026-11-27).** [Acta vigente](03-estado-actual-y-roadmap.md#f7-final-uuid-aprobado-pg1-interrumpido-por-timeout-y-revision03-2026-11-27): no schema/migracion adicional,0001-0011/backend del instalador sin cambios. Paquete extraido/setup/admin/raiz/ledger/no-op/sellado/negativos/update/backup cifrado/restore real acreditados en UUID1/1/50.72s/sin omitidas. PG1 excedio1200s sin reporte final y dejo una UUID sin sesiones, no origen; snapshot completo y catalogo ACL-seguridad de0011/72/12 conservados READ ONLY. Driver ahora escribe logs privados directamente y presupuesta por TTL restante/reserva180s, Job Object Windows para solo nuevos descendientes propios, cierre de procesos antes de cleanup de UUID propias bajo captura vigente. UUID preexistentes solo por nombre exacto aprobado en manifest/pending_uuid_cleanup, nombre/owner/sesiones/clúster verificados, sin FORCE. PG0694/108 omitidas/Ruff/pip; solo driver/tests cambian, huella69653b18/230 archivos/revision03,54 protegidos y frontend previos intactos. Captura nueva/confirmacion obligatorias para limpieza residual y reensayo, no cierre/homologacion por gate parcial.

**F7 final: Corte2 bloqueado en verificador de boveda, lote local corregido (2026-11-27).** [Acta25](03-estado-actual-y-roadmap.md#f7-final-corte2-bloqueado-en-boveda-y-correcciones-locales-2026-11-27): no cambio de esquema/revision/guardas/grants. encrypted_secrets usa secret_version, no version; consulta corregida y regresion AES con version7, causa42703 demostrada READ ONLY. Context manager prepara recursos/transportes pero no absorbe fallos de codigo consumidor; conexiones realmente indisponibles conservan503. Backup AES-GCM con DEK envuelta/contexto por instancia/head/hash ahora es la fuente del restore: descifrado autenticado a temporal privado, hash y limpieza finally antes/despues de pg_restore; no restaurar original sin pasar por cifrado. Fixture nuevo ejecuta backend extraido con imports/soporte realmente distribuidos, sin PGPASSWORD ni DSN de origen heredados; fuente UUID estricta y diagnostico por etapa. JUnit impide un falso exito por ensayo omitido.40 focales/PG0686/108 omitidas/Ruff/pip; nueva huella7e53bbd8/230 archivos/seis propios modificados,54 protegidos/frontend previos intactos. UUID inicial fallo1/23.53s/PG1 no iniciado/todos los sellos revocados; origen0011/72/12/hashes completos/ACL-seguridad intactos READ ONLY/UUID0. Esperar nueva captura y confirmacion revision-02, no cierre ni homologacion real por PG0.

### Bloque Final F7 Corte1: Bootstrap Y Distribucion (2026-11-26)

[Acta25](03-estado-actual-y-roadmap.md#25-bloque-final-f7-corte1-2026-11-26)/[contrato10](05-paquetizacion-instalacion-y-actualizaciones.md#10-bloque-final-f7-asistente-y-distribucion-2026-11-26): procesos logicos separados de bootstrap/runtime/update, sin tablas ni migraciones nuevas. Origen actual sellado0011/72 tablas/12 terminales queda intacto; nunca detectar virginidad a partir de una caida. Estado SO privado prepared/paired/installing/sealed, O_EXCL/fsync/ACL y DPAPI; reinicio con directorio existente no reabre. Runtime normal deniega setup; lanzador de paquete verifica arbol SHA256/TLS explicito o proxy aprobado, sirve SPA y delega ASGI al runtime solo tras sellado, sin buffering ni transportar credencial migradora al runtime. Bootstrap DPAPI contiene runtime/RSA/CSRF/origen/CA/raiz referenciada, no password migrador; identidad y formato comprobados antes de construir API. Configuracion funcional sigue en BD, sin .env operativo nuevo ni seeds.

Prueba de ambos roles por libpq/consultas READ ONLY con timeouts y endpoint IP fijado; externo verify-full/CA publica/hostname, roles no privilegiados y btree_gist previa. Alembic via conexion migradora controlada hasta0011, snapshot antes/despues de segunda corrida y grants runtime/constraints/72 tablas; deployment_instances y primer admin/audit_events/release_history existentes, sin alterar guardas. Fallo despues de checkpoint queda recovery-required. Empaquetador por allowlist/manifiesto SHA256/tamanos/head/target y ZIP estable; compila soporte puro de comparadores inmutables mediante AST, con hashes de procedencia, sin CLI de ensayos. Actualizador mantiene lock/config lock/quietud/mantenimiento, DEK AES256-GCM envuelta por raiz, restore UUID real/comparacion F11 acotada/ACL/grants/boveda, preservacion/ledger CAS propio;0011->0011 sin nuevo DDL y reapertura explicita, no aplica drivers historicos.

Validado localmente PG0679/108 omitidas/Ruff/pip/Angular230/Architect434.15kB/visual18-14-143/paquete dry-run reproducible. Huellaeb97bb06/230 archivos;54 protegidos/API18636/UI24780/cero sellos/mantenimiento/8445 cerrado. No SQL/UUID/PG1/captura/reinicio de servicios en Corte1; nuevas rutas SQL/restore cliente externo aun no homologados, Corte2 propio pendiente.0001-0011/scripts/logos/locks/helpers inmutables; F1-F12 cerradas de dominio, no cierre final F7 por esta validacion sintetica.

**Inventario vigente tras cierre F12 local/sintetico (2026-11-26).** [Acta24 definitiva](03-estado-actual-y-roadmap.md#cierre-f12-tras-release0011-2026-11-26) sustituye los inventarios/proyecciones historicos siguientes: head20261126_0011/72 tablas/12 releases terminales (11 succeeded/1 failed historico),67 tablas/valores anteriores preservados e import_jobs/import_rows/export_jobs/retention_policies/backup_records creadas y vacias, sin seeds. UUID4 y PG1 completo753/0 fallidas, tres restores reales before/recorded/terminal con catalogo/ACL/seguridad/grants/boveda/no-op y CAS complete/succeeded/version2/F12_LOCAL_VERIFIED; raiz/huella aprobada5c79247d intactas. Verificacion independiente runtime READ ONLY/ROLLBACK/cero UUID/constraints sin validar/sellos F8-F12/mantenimiento; API18636/8000 y UI24780/8443 actualizadas, rutas/chunks/proxy/TLS verificados con certificado identico/8445 cerrado.0001-0011 ahora inmutables; no repetir apply0011/gates ni administracion sin nueva autorizacion/captura. Runtime sin shell/credencial administrativa, flags nuevos fail-closed/agente separado no instalado/retencion sin purga. F8-F12 cerradas localmente, no homologacion cliente/AV/proveedor/agente/custodia ni E2E integrado; Wizard/empaquetador post-F12 siguen separados/nueva autorizacion.

### Incremento F12 Corte 1 Autorizado (2026-11-26)

**Corte2 bloqueado en JSONB; lote local corregido sin aplicar0011.** [Acta24](03-estado-actual-y-roadmap.md#f12-corte2-bloqueado-en-jsonb-y-correccion-integral-local-2026-11-26): dos errores imports409 comparten ck_f12_operation_payload y binding Python None->JSON null. Modelos JobRun.operation_payload/ImportJob.result_ids pasan SQL NULL via none_as_null=True, sin relajar schema; prueba READ ONLY virtual conserva rechazo del JSON null explicito. Guardia de staging lider niega capturas globales/otro departamento; diagnostico de fixture solo metadatos.70 focales/PG0646/107 omitidas/Ruff/pip aprobados, nuevo manifiesto200 archivos incluidos tests/huella5c79247d. No PG1/CAS/drenaje/release, origen0010/67/11 terminales/cero UUID/raiz intacta/sellos revocados. Nueva captura visible y confirmacion antes del gate real; F12 abierta/Wizard-empaquetador post-F12.

**Corte2 bloqueado antes de PG1/release; no cambio arquitectonico productivo.** [Acta24](03-estado-actual-y-roadmap.md#f12-corte2-bloqueado-en-fixture-y-corregido-localmente-2026-11-26): caso UUID de esquema/no-op/preservacion/grants aprobado, etapa completa1/3 errores por POST incorrecto del fixture. Solo tests corregidos a PUT/versiones actuales con prueba PG0 de contrato, PG0640/107 omitidas/Ruff/pip aprobados; huella760c5e intacta. No backups/restores/CAS/release F12, origen0010/67 tablas/11 terminales/cero UUID/tablas F12/raiz intacta confirmado READ ONLY. Driver revoco sellos y no dreno API; esperar nueva captura visible/confirmacion, sin reutilizar permisos. F12 no cerrada/Wizard-empaquetador post-F12.

**Corte2 preflight bloqueado antes de UUID/PG1; cluster recuperado por contingencia puntual.** [Acta24](03-estado-actual-y-roadmap.md#f12-preflight-de-corte2-y-recuperacion-puntual-pid27420-2026-11-26): PID27420 inexistente/5432 libre/backup ACL privada y doble verificacion/hash antes de retirada expresamente autorizada; no reset/restore/otros procesos. init-dev/check y runtime READ ONLY posteriores confirman0010/67 tablas/11 terminales/F11 succeeded-v2/cero UUID/tablas F12/raiz-huella intactas. No migracion0011/CAS/drenaje/API nueva; sellos revocados/sin mantenimiento/8445 cerrado. Esperar captura visible propia F12 y confirmacion; permiso PID consumido, no garantia de semantica PG1 por recuperar servidor. Wizard/empaquetador post-F12.

**Corte1 implementado en codigo/validado localmente,0011 sin aplicar.** [Acta24 resultado](03-estado-actual-y-roadmap.md#f12-corte1-implementado-y-validado-localmente-2026-11-26): cinco modelos/revision, servicios/API, cifrado separado de secretos64KiB, payload F12<=16MiB/AAD formato2, Angular y herramientas propias. Comparador F11 cuatro objetos/DDL saneado/ACL/seguridad y checks pre-CAS reutilizados sin modificar helpers historicos. PG0639/107 omitidas/Ruff/pip/Angular224/build433.28kB/visual34-78/374 muestras de contraste aprobados; simulaciones no acreditan SQL/AV/agente/restore reales.72 tablas proyectadas/no instaladas; origen conocido0010/67/11 terminales, cero sellos F8-F12/maintenance/8445, servicios no reiniciados. Esperar nueva captura y confirmacion Corte2; F8-F11 cerradas/F12 abierta/wizard-empaquetador post-F12.

[Acta24](03-estado-actual-y-roadmap.md#24-f12-autorizada-en-dos-cortes-2026-11-26) gobierna propuesta0011 desde0010, cinco tablas import_jobs/import_rows/export_jobs/retention_policies/backup_records (72 proyectadas/no instaladas), FK RESTRICT/version/indices y guardas/auditoria transaccionales.67 tablas/datos previos intactos; solo0011 puede ampliar vocabularios cerrados de audit_events/flags/secret_key_versions/job_runs. Los jobs de recurrencia conservan principal/revision obligatorios; nuevas clases humanas de import/export pueden omitir identidad tecnica bajo CHECK condicionado, sin inventar principal ni relajar recurrencia. No aplicar0011/PG1/UUID/admin/captura/reiniciar8000-8443 en Corte1.

ImportJob vincula job_runs/actor, formato/entity_type/file_hash/mapping/headers/config_hash/preview_hash/expiry/state/version/idempotencia y archivo cifrado con key_id/nonce. ImportRows vinculadas por import_id/preview_version/row_number, filas normalizadas cifradas/row_hash y errores row-column-code sin contenido sensible; nunca FK a entidad no creada. Preview por API solo expone titulo/fechas/horizonte normalizados al actor autorizado, nunca columnas arbitrarias ni ciphertext. ExportJob vincula job/requester/evaluacion final, formato/corte/alcance/filas/bytes/hash/expiry y resultado cifrado. SecretKeyVersion con propositos F12 separados envuelve DEK; los binarios grandes no se meten en encrypted_secrets de64KiB. No plaintext persistido de staging/resultados en JSONB, logs o archivos publicos; cifrado AES-256-GCM/AAD por instancia/owner/version y nonces independientes.

Servicio de imports reutiliza DTO/validadores/altas de operaciones y metadata F9. Dry-run solo SELECT mas trazabilidad/staging, no altas de dominio ni siquiera con SAVEPOINT rollback. Commit revalida huellas/rol/alcance/config/catalogos/referencias bajo configuracion y orden departamento-usuarios-plan-objetivo-tarea; alta/version/historia/outbox/auditoria en una transaccion, sin commits en routers. Jobs terminales inmutables e idempotencia actor/tipo/clave. Reportes solo snapshots finales e items F6, reautorizacion en descarga, limites y auditoria antes de headers. Nucleo de formatos usa openpyxl/defusedxml/ReportLab mantenidos, limites ZIP/XML/celdas y texto seguro; no parser XLSX manual ni PDF remoto.

Consola avanzada usa salud sanitizada/metadatos de backup/retencion sin secretos/rutas. BackupRecord registra job/instancia/revision/hash/manifiesto/tamano/ref privada/resultado de restore, nunca descarga de dump por SPA. RetentionPolicy categoria/dias/legal_hold/responsable/aprobacion/version no concede DELETE de historia. Agente separado autentica capacidades y solo comandos/destinos fijos; ausencia falla cerrado, runtime no shell ni credenciales migrador. Herramientas f12 propias reutilizan comparador F11 con cuatro equivalencias acotadas/DDL saneado y catalogo completo/ACL/seguridad/pre-CAS, sin modificar helpers historicos. Flags imports/executive_reports/advanced_operations no sembrados; no worker/API0011 contra origen0010. F8-F11 cerradas, F12 en curso/no migrada; Wizard/empaquetador post-F12.

### Incremento F11 Autorizado (2026-11-26)

**F11 cerrada local/sintetico mediante recuperacion04.** [Acta23](03-estado-actual-y-roadmap.md#cierre-f11-tras-recuperacion-intento04-2026-11-26): equivalencia limitada de los cuatro objetos acreditada en restores reales recorded/terminal; catalogos/ACL/grants/guardas/boveda/preservacion aprobados y CAS complete/succeeded/version2. Origen0010/67 tablas/11 releases terminales/nueve tablas nuevas vacias; mantenimiento retirado por driver/cero UUID y sellos/raiz y evidencia preservadas. API23412/8000 sin PGPASSWORD y salud200/200/403; HTTPS8443/main.js/proxy verificados con certificado local/hostname/8445 cerrado. Advertencia de confianza en navegador integrado conservada como limite, sin modificar TLS/Secure ni afirmar E2E. F12 bloqueada/wizard-empaquetador posteriores a F12; no homologacion cliente/proveedor.

**F11: comparador/recuperacion integrales preparados para04, sin ejecucion.** [Acta23](03-estado-actual-y-roadmap.md#preparacion-f11-intento04-con-auditoria-integral-2026-11-26): cuatro objetos conocidos con equivalencia constante exacta, catalogo public/dump completos auditados y comparacion adicional de ACL/propietarios/seguridad de funciones/vistas/politicas/secuencias. TTL/catalogo/raiz antes del CAS y seguridad despues;167 pruebas/Ruff/pip aprobados. Ningun bloqueo cosmetico adicional confirmado, sin prometer terminal antes de restore real. Nueva huella y comando04 documentados, esperar captura/confirmacion; mantenimiento intacto/cero sellos y UUID/API detenida/originales-01-02-03 preservados/F11 abierta/F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: recovery03 ejecutado/bloqueado en indice F8.** [Acta23](03-estado-actual-y-roadmap.md#recuperacion-f11-intento03-bloqueada-en-indice-f8-2026-11-26): cast por elemento observado en restored_def de uq_f8_local_kind frente a cast de array completo en source_def; el comparador estricto lo rechazo porque la nueva forma solo se habilito para F11. Ambos textos saneados quedan en evidencia, sin filas/secretos. No CAS/terminal/API/reapertura;0010/67 tablas/11 releases/propia validation-running-version1, mantenimiento intacto/cero UUID y sellos. Nueva decision y validacion antes de extender reglas o capturar de nuevo; F11 abierta/F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: comparador preparado para03, sin ejecucion.** [Acta23](03-estado-actual-y-roadmap.md#preparacion-f11-intento03-con-diagnostico-ddl-2026-11-26): se admite un fragmento constante adicional de casts por elemento solo en el indice de proveedores; se preservan definicion restante y firmas/propiedades pg_index estrictas. Diagnostico DDL saneado source_def/restored_def en fallos del indice y triggers conocidos;135 pruebas/Ruff/pip aprobados. Dump y catalogo READ ONLY coinciden; no se puede reconstruir el DDL del destino02 ya eliminado. Nueva huella/directorio03 requieren captura visible y confirmacion; mantenimiento/raiz/evidencias intactos, cero sellos y UUID/API8000 detenida/F11 abierta/F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: intento02 ejecutado y bloqueado, no cierre.** [Acta23](03-estado-actual-y-roadmap.md#recuperacion-f11-intento02-bloqueada-en-indice-2026-11-26): comparacion canonica rechazo RESTORED_INDEX_DEFINITION_DIFFERS/uq_f11_provider_name_scope; no se alcanzo CAS/terminal ni verificacion integral de recorded. Origen0010/67 tablas/11 releases/propia validation-running-version1 confirmado por runtime READ ONLY/ROLLBACK; mantenimiento intacto/API8000 detenida/cero UUID y sellos, raiz/evidencia intactas. No asumir equivalencia de nuevas formas sin ambas definiciones; nueva decision/captura antes de otro intento. F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: comparacion canonica acotada validada localmente.** [Acta23/nueva huella](03-estado-actual-y-roadmap.md#comparador-f11-corregido-y-validado-localmente-2026-11-26):96 pruebas/Ruff aprobados. Dos indices y dos triggers admiten solo tres representaciones constantes del mismo array, resto del SQL literal y catalogo/funcion guard se comparan estrictamente; objetos desconocidos no se normalizan. Diagnostico via dump/catalogo READ ONLY/ROLLBACK, sin escrituras/restores/API/captura; evidencia original/fallida intacta, mantenimiento intacto/sellos F8-F11 ausentes. Limite del snapshot historico no conservado en acta; esperar captura visible/confirmacion antes de recovery.0010 inmutable/F11 abierta/F12 bloqueada.

**F11: contingencia ejecutada y bloqueada, no cierre.** [Acta23](03-estado-actual-y-roadmap.md#recuperacion-f11-bloqueada-en-recorded-2026-11-26): before restaurado sin upgrade y recorded restaurado pero no verificado; comparacion detecta indexes/triggers, sin CAS/terminal ni cambios de esquema. Origen0010/67 tablas/11 releases/propia validation-running-version1 confirmado por runtime de solo lectura/ROLLBACK. Mantenimiento presente/API8000 detenida/cero UUID y sellos F8-F11; raiz y evidencia original intactas. No afirmar equivalencia semantica de triggers aun ni reaplicar0010; nueva decision/captura antes de reintentar. F12 bloqueada/wizard-empaquetador posteriores a F12.

**Contingencia preparada/no ejecutada:** [acta23](03-estado-actual-y-roadmap.md#preparacion-de-contingencia-f11-sin-ejecucion-2026-11-26). Herramienta propia para0010 e intento running, evidencia nueva separada/delta de tres herramientas fijado por hash, sin Alembic ni cambios de esquema.59 pruebas locales/Ruff focal aprobados, comparacion semantica limitada a dos indices conocidos; causa productora del fallo original no demostrada. Sin SQL/captura/UUID/recovery/reapertura; mantenimiento presente/API8000 detenida/sellos F8-F11 ausentes, ultimo conteo UUID0 no actualizado.0010 inmutable/F11 abierta/F12 bloqueada.

**F11 vigente en contingencia tras0010 aplicada, no cierre.** [Acta23](03-estado-actual-y-roadmap.md#release-f11-bloqueada-tras-aplicar0010-2026-11-26): UUID2/26.99s y PG1536/0 fallidas/918.73s aprobados. Tras drenaje/before/restore,0010/no-op/preservacion, fallo RuntimeError durante recorded; origen real0010/67 tablas/11 releases y propia F11 validation/running/version1. Nueve tablas nuevas vacias, raiz/hash before verificados; mantenimiento presente/API8000 detenida, cero UUID/sellos F8-F11.67 ya no es proyeccion y0010 ahora es inmutable; no repetir origen0009 ni atribuir causa exacta/corrupcion sin diagnostico. Recuperacion requiere decision/captura nuevas, sin retirar mantenimiento ni modificar ledger/manifest manualmente; F8-F10 cerradas/F12 bloqueada/wizard-empaquetador despues de F12. Sustituye inventarios/estados inferiores en lo actualizado, no homologacion.

**Estado vigente tras PG1 bloqueado:** [acta23](03-estado-actual-y-roadmap.md#pg1-f11-bloqueado-y-correcciones-locales-2026-11-26) sustituye resumenes inferiores en lo actualizado. UUID2/28.41s; PG1 previo528/7 fallidas/865.64s, sin drenaje/release.0010 no aplicada ahora amplia el CHECK de audit_events mediante pg_get_expr/OR, preservando todos los tipos previos y agregando solo nueve eventos F11; no ampliar grants ni desactivar auditoria. Corregidos fixtures de IP/evento/boveda. PG0433/103 omitidas/12 advertencias/15.44s, Ruff/pip/diff aprobados; sin nueva conexion PG/servicios, sellos F8-F11/mantenimiento/index.lock/perfiles F11 ausentes y evidencia conservada. Semantica SQL corregida pendiente de nueva captura visible/UUID/PG1; ultimo origen0009/58 tablas/10 releases,0010 sin aplicar/67 proyectadas. F8-F10 cerradas/F12 bloqueada/wizard-empaquetador despues de F12; no cierre ni homologacion.

F11 en implementacion parcial, no migrada/cerrada; F8/F9/F10 cerradas/origen conocido20261126_0009/58 tablas/10 releases. [Contrato SDD](01-spec-driven-development.md#contrato-f11-autorizado-2026-11-26)/[acta23](03-estado-actual-y-roadmap.md#23-f11-autorizada-inicio-y-dependencias): backend/API/worker y UI21 presentes. Evidencia previa PG0:406 aprobadas/94 omitidas,152 F11 focales, Angular213/213/build432.79kB/Ruff/pip aprobados. Driver visual reparado/matriz aislada68 capturas1280/360 CSS/142 peticiones API interceptadas/cero errores/8445 cerrado. Flags no habilitables; compatibilidad workers previos0010/herramientas/gates/semantica PG pendientes. Head unica0010 no aplicada/67 tablas proyectadas; no artefacto/worker contra0009, sin BD real/captura administrativa/UUID/PG1/release/reinicio8000-8443 en este paso. F12 bloqueada/Setup Wizard y empaquetador in-house posteriores a F12, sin Bitbucket/sync ni homologacion.

Revision0010 en codigo, posterior a20261126_0009, nunca editar0001..0009. Inventario contrastado con modelos F7/F9: integration_configs/integration_health_checks/job_runs ya existen, se reutilizan sin duplicarlas. Nueve tablas nuevas propuestas: external_identities, sso_transactions, sso_assertion_uses, api_keys, task_external_links, webhook_inbox, webhook_subscriptions, webhook_deliveries y webhook_attempts; **67 tablas proyectadas tras0010**, no inventario instalado. Reutilizar tambien service_principals/transactional_outbox/boveda/audit_events/task_history, no duplicar identidad tecnica ni mutar hechos append-only. Config mutable versionada, replay consumido/inbox/intentos append-only, FK RESTRICT/indices/uniques y grants minimos. Cero seeds/defaults de negocio; preservar las58 tablas/valores/raiz existentes. Expansion nullable de refresh_sessions para identidad/instante/deadline federados integrada en emision/refresh y comprobacion comun de sesiones en codigo, sin alterar el flujo local. Triggers F7/F8 conservados y sus checks previos envueltos por OR de tipos F11 mediante pg_get_expr, sin reemplazar funciones historicas; guardas F11 adicionales, sin afirmar semantica PostgreSQL verificada por AST.

Callbacks SSO se separan de finalizar sesion: start same-origin crea correlacion de un uso/expirable, nonce/PKCE cifrados y prueba browser-bound HttpOnly/Secure/SameSite=Strict; callback verifica protocolo y registra resultado, no emite por si solo sesion. POST finish same-origin verifica prueba del navegador, origen y estado no consumido antes de emitir la sesion OCOTE. Para SAML, excepcion de formulario limitada al callback UUID canonico, maximo1MiB y dos campos unicos; autenticado por firmas/correlacion, sin cookie necesaria en ese POST cross-site. Redireccion303 solo con UUID de transaccion/no-referrer; queries SSO redactadas en access log. Auth_time/AuthnInstant firmados recientes (30s), refresh sin ampliar deadline, vinculo/proveedor/usuario/alcance revalidado y revocacion selectiva de familias. La ventana maxima de revocacion IdP y emergencia local son configuracion explicita ensayada antes de activar, sin valores de negocio precargados.

SSO utiliza adaptadores mantenidos, perfil JIT minimo cifrado como version2 del contexto existente y mapeo unico limitado; prueba administrativa no crea usuario/sesion, resultado ligado a revision/configuracion/emergencia y activacion separada<=10min. API keys usan rutas /api/v1/service, interseccion vigente y rotacion revoca-inserta atomica sin ampliar delegacion. DevOps verifica repositorio/recurso fuera de transaccion y revalida actor/tarea/conector al guardar; ramas con nombre conservador/URL derivada, baja logica terminal. Inbox autentica antes de parsear, deduplica delivery/hash y rechaza colision sin tocar dominio. Webhooks capturan revision/secreto/cuerpo minimo/evento/backoff explicito; worker propio runtime/head0010, leases90s/intent append-only/fencing/recuperacion ambigua y red fuera de transaccion. Replay crea entrega nueva ligada y revalida alcance; GET sin cuerpo/secreto. Flag ausente/codigo no instalado falla cerrado; probar no activa, editar invalida prueba. Compatibilidad de workers anteriores con0010 todavia pendiente, no editar helpers historicos.

Viabilidad SSO bloqueada por dependencias mantenidas ausentes mientras requirements.lock es intocable; no reemplazar XMLDSig/LDAP por implementaciones propias ni instalar paquetes sin lock. Excepcion acotada pendiente de decision explicita; no nueva migracion/modelos/endpoint implementados por esta descripcion.

**F10 cerrada local/sintetico (2026-11-26).** Inventario real head20261126_0009/58 tablas/10 releases terminales tras release2dba12c3-8b0e-4ea5-95c0-99857261562f; ocho tablas nuevas vacias/sin seeds y datos previos preservados. UUID0008->0009/no-op/protecciones2 aprobadas/12.32s; PG1 final346 aprobadas/0 fallidas/776.26s. Tres backups/restores UUID/grants minimos/boveda/raiz verificados; cero UUID/sin mantenimiento y sellos F8/F9/F10 revocados/ausentes. API actualizada8000 live/ready200 y ready403 sin token, Angular21/F10 https://localhost:8443/proxy200/chunks reales,8445 cerrado; SSL/AUTH_ORIGIN/Secure intactos. [Acta22 de cierre](03-estado-actual-y-roadmap.md#cierre-f10-tras-la-release0009) gobierna;0001..0009 inmutables, no repetir apply0009 ni administracion sin nueva autorizacion/captura. Estados F10 inferiores anteriores historicos; no homologacion cliente/proveedores, F11..F12 bloqueadas y wizard/empaquetador posterior a F12.

**Estado F10 tras ensayo PG bloqueado:**0009 aprobada en UUID/no-op/protecciones2, pero no aplicada al origen; PG1:342 aprobadas/3 fallidas/881.35s impidio drenaje/release. Serializacion de reparto usa el bloqueo de notification_rules sin FOR UPDATE sobre transactional_outbox append-only ni grants nuevos. Expectativas no-store/readiness corregidas; PG0 actualizado252/94/Ruff/pip limpios, repeticion PG1 pendiente de nueva captura visible F10. Origen verificado0008/50 tablas/9 releases/cero UUID/sin mantenimiento; sellos F8/F9/F10 revocados/ausentes. [Acta22](03-estado-actual-y-roadmap.md#ensayo-postgresql-f10-bloqueado-antes-de-release) gobierna, sin cierre ni inventario58 instalado; F11..F12 y wizard/empaquetador mantienen sus bloqueos. Estados inferiores anteriores historicos en lo sustituido.

**Implementacion F10 en codigo, no esquema instalado:** ocho modelos/revision20261126_0009, servicios/API/transporte/worker y UI implementados. PG0:251/94 omitidas/Ruff/pip y Angular192/192/build431.22kB/visual sintetico38 aprobados; no prueban aun DDL/triggers/grants/leases reales. Origen conocido0008/50 tablas/9 releases;58 tablas sigue siendo objetivo. Worker F10 incorpora pasada de recurrencia compatible con head0009 sin modificar el helper F9; ninguna entrada F10 se ejecuta contra0008. [Acta22](03-estado-actual-y-roadmap.md#avance-tecnico-f10-previo-a-administracion) gobierna evidencia y liberacion pendiente.

**F10 autorizada/en curso (2026-11-26), no cerrada ni migrada.**0009 propuesta posterior a0008 agrega notification_connectors/checks, notification_rules/preferences, notifications/deliveries/dispatches y calendar_feeds (ocho tablas;58 tras aplicacion, no instaladas aun). Boveda/outbox existentes reutilizados; sin seeds y preservacion integra de0008/50 tablas/9 releases/F8-F9 cerradas. Contratos SDD F10 y acta22: SMTP/Slack/Teams/Telegram, flags fail-closed, red fijada/TLS y entregas lease/fencing fuera de dominio; feed privado revocable solo lectura. F11..F12 bloqueadas, wizard/empaquetador despues de F12; bloqueos F10 inferiores historicos.0001..0008 inmutables.

**F9 cerrada local/sintetico (2026-11-26).** UUID0007->0008->no-op/preservacion/protecciones2 aprobadas/13.01s y PG1 final294 aprobadas/0 fallidas/528.27s, una advertencia conocida. Release bf0b4ae8-d7c4-41d4-aeaf-41f64cc19723 aplicada: head0008/50 tablas/9 releases terminales;18 tablas F9 instaladas vacias/sin seeds y datos previos preservados. Tres backups/restores UUID con ACL/no-op/grants/boveda verificados; cero UUID/sin mantenimiento y ambos sellos revocados/ausentes. API8000 live/ready200; Angular21/F9 https://localhost:8443/proxy ready200/bundle comprobado,8445 cerrado; arranque sin PGPASSWORD y AUTH_ORIGIN/SSL/Secure intactos. PG0 previo210/84/Ruff/pip y Angular186/build/visual38 conservados.0008 inmutable: no repetir apply ni administracion sin nueva autorizacion/captura privada explicita. Evidencia4b8ff633-7a73-43f3-af0e-cfb7c29c7b2c/acta21; pendientes/resultados inferiores anteriores son historicos. No homologacion cliente; F10..F12 bloqueadas y wizard/empaquetador posterior a F12.

**Drenaje F9 nativo verificado, release pendiente:** Win32 sustituye completamente PowerShell en f9_local: TCP IPv4/IPv6, handle estable, imagen/comando factory/directorio del checkout, reconsulta y terminacion/espera verificadas. Nueve pruebas/Ruff/propiedad API real aprobados sin detener origen; PG0 actualizado207/84. Preflight inicial rechazo factory relativo y revoco relevos antes de PG1; nueva captura privada explicita pendiente. Preview8445 cerrado; la politica de PowerShell permanece intacta.

**F9 autorizada/en curso, no cerrada:** [acta F9](03-estado-actual-y-roadmap.md#21-f9-autorizada-ejecucion-en-curso). Codigo0008/18 modelos y servicios/API/Angular implementado: service_principals/job_runs/transactional_outbox, DAG/impedimentos, plantillas/recurrencia, campos/etiquetas, comentarios y saved_views; calendarios F8 reutilizados. Worker runtime acotado y release propios preparados, no ejecutados en origen. Inventario conocido sigue0007/32 tablas/8 releases;50 tablas es objetivo de0008, no conteo instalado. PG0:198 aprobadas/84 omitidas, Ruff/pip limpios; Angular186/186/build421.93kB iniciales y visual38 capturas1280/360 CSS aprobados. DDL/triggers/privilegios/actores/transacciones/restores aun requieren ensayo UUID/PG1/preservacion y release; la validacion visual interceptada no los acredita. F8 cerrada; F10..F12 bloqueadas, sin transporte/API externa ni wizard/empaquetador.

**F8 cerrada local/sintetico:** [acta20](03-estado-actual-y-roadmap.md#estado-f8-tras-la-release0007), head20261125_0007/32 tablas incluyendo Alembic/8 releases terminales; **PG1 final223 aprobadas/0 fallidas**,596.53s/una advertencia conocida. Reset de reautenticacion con flush antes de otra mutacion, misma transaccion/sin commits adicionales ni DDL, validado en PG real. PG0 previo147/76 omitidas y Ruff/pip aprobados; Angular175/build/visual1280-360 CSS previos conservados.32 tablas/configuracion/instancia/raiz y codigo durante PG1 intactos, cero UUID restantes; live/ready/8443 en200, relevo revocado inmediatamente/ausente.0001..0007 inmutables; siguiente esquema requiere0008/autorizacion. Custodia/proveedores/ClamAV reales pendientes, cargas cerradas; no homologacion cliente ni autorizacion F9..F12. Estados F7/F6 siguientes historicos.

### Modelo F8 instalado

[Revision0007](../backend/alembic/versions/20261125_0007_enterprise.py) y [modelos F8](../backend/app/models/enterprise.py): seis tablas nuevas, cero filas precargadas en origen. El inventario empresarial de47 nombres proyectados tiene ahora12 materializados minimos F7/F8 y35 pendientes; las columnas/contratos extendidos proyectados no se declaran completos.

| Tabla F8 | Contrato instalado |
| --- | --- |
| security_policies | Singleton explicito, politica/limites tipados con techos fijos, version y revision auditada; sin seed |
| feature_flags | Code cerrado/instalado, enabled/version/revision; futuro no instalable mediante flag |
| private_assets | Bytes PNG/JPEG recodificados/escaneados/hash, sin DELETE/TRUNCATE runtime ni publicacion anonima |
| organization_profiles | Texto/tokens/logo privado por version/revision; nombre institucional conserva autoridad system_settings |
| calendar_configs | Organizacion o departamento, weekday_mask e inheritance explicitos, version/revision |
| calendar_holidays | Fecha civil/festivo activo-inactivo/revision, sin DELETE ni cambio de compromisos |

configuration_revisions agrega secuencia BIGINT global; users agrega contador/ventana/bloqueo, refresh_sessions.last_seen_at y vencimientos dinamicos sin prolongar familia. integration_configs agrega object_storage S3/Azure/alcance/owner secreto/revision; activacion exige prueba actual <=10min (sustituye15min F7). evidence_files captura storage_config_id/version para objetos nuevos, null historico mantiene local. FK, historial, originales/finales/root_key_ref y grants minimos preservados. Sin cambio de roles/formulas, seeds, purga, colas ni wizard.

[Transporte HTTPS](../backend/app/core/object_storage.py) valida TLS/SNI y DNS/IP allowlist sin redirects; S3 SigV4/Azure Shared Key, probes UUID privados, hash y borrado solo de sonda/objeto nuevo compensado. [Selector de evidencia](../backend/app/services/object_integrations.py) prioriza departamento/organizacion y usa referencia capturada al descargar. AES-GCM write-only purpose object_storage en raiz DPAPI existente; nada de secretos en GET/SPA/logs. Blocklist offline NCSC/SecLists empaquetada/licenciada/hash fijo; no egress de contrasenas. Tests de transporte sinteticos, sin servicio externo/identidad administrada/antivirus real homologados; custodia pendiente/cargas cerradas.

Estado vigente: [incremento F7 acotado completado local/sintetico](03-estado-actual-y-roadmap.md#cierre-del-incremento-f7-acotado), head0006/26 tablas/siete releases, datos F6 preservados. Seis tablas F7 minimas implementadas de las47 proyectadas;41 nombres restantes sin crear y columnas/contratos extendidos aun futuros. Angular21 LTS; PG0:105/73 omitidas, PG1:178, Angular171/build/visual1280-360 CSS/Ruff/pip aprobados; API live/ready200 y relevo administrativo eliminado. Raiz de boveda nueva DPAPI externa y AES-256-GCM persistido/write-only, sin sustitucion de claves de autenticacion. Custodia BD/API/UI disponible pero contactos vacios, proveedores sin configurar/cargas cerradas. Setup Wizard y empaquetador in-house diferidos al cierre final posterior a branding/F8..F12; fases aun bloqueadas. Inventario F6 y restricciones documentales siguientes son antecedentes, no estado actual ni homologacion cliente.

### Modelo F7 minimo instalado

La [revision0006](../backend/alembic/versions/20261125_0006_vault.py) es autoridad del esquema instalado, sin seeds; [modelos](../backend/app/models/platform.py) y [servicio](../backend/app/services/platform.py) concretan este incremento. No confundir con campos del inventario objetivo de seccion8:

| Tabla instalada | Contrato actual |
| --- | --- |
| deployment_instances | UUID singleton, root_key_ref inmutable, version y contactos nullable titular/suplente distintos; una identidad tecnica, sin setup_state/wizard ni custodios inventados |
| configuration_revisions | UUID append-only por mutacion, actor/request_id/entity/reason y changed_keys sanitizados; no contador global BIGINT ni diff secreto |
| secret_key_versions | UUID/instancia/proposito/epoch, wrapped_dek48bytes con tag incluido, nonce12bytes, raiz referenciada; append-only/nonce unico |
| encrypted_secrets | UUID owner/proposito/version/key FK, ciphertext con tag incluido/nonce separados; append-only/nonce unico/version unica; AAD autentica contexto |
| integration_configs | Dos kinds locales, JSONB de root o port/timeout cerrado, version de edicion distinta de config_revision, prueba y activacion separadas; sin centro/proveedores F8 |
| integration_health_checks | Append-only de revision probada/resultado/actor/request_id, vigencia de activacion15min; sin jobs/latencia prometidos |

Runtime sin INSERT de instancia ni DELETE/TRUNCATE en estas seis tablas; rol migrador inicializa identidad/raiz solo en release explicita. Estado/configuracion no se escribe al arrancar. Secretos limitados a100 owners por rotacion/listado/413, no truncar. Raiz DPAPI ausente/corrupta falla cerrada, nunca regenerar. Custodia incompleta no bloquea autor unico local ni se interpreta como entrega operativa. Puerto ClamAV solo loopback; evidencia usa exclusivamente BD activa/verificada y reescanea cada publicacion. Backup UUID con secreto sintetico cifrado y copia de raiz DPAPI fue descifrado; misma cuenta Windows, no recuperacion entre equipos. Wizard, empaquetado, referencias tipadas ampliadas y tablas/columnas restantes requieren sus etapas/autorizaciones.

Version documental: 2.0 con F6 local autorizada/implementada/migrada el2026-11-25.19 tablas de dominio/20 contando alembic_version, head20261125_0005. Analitica/evaluaciones/exports internos por alcance; D03/D08/RN-06 ratificados. Aceptacion del operador/cierre operativo F5 y almacenamiento/ClamAV reales pendientes, cargas cerradas. F7 bloqueado, sin produccion/nube. [Estado/evidencia vigente](03-estado-actual-y-roadmap.md#17-analitica-evaluaciones-y-exports-f6-local-2026-11-25); conservar actas historicas.

La [especificacion SDD](01-spec-driven-development.md) gobierna RN-01 a RN-07, RF-01 a RF-15 y tokens. El [roadmap](03-estado-actual-y-roadmap.md) distingue evidencia de propuesta y fija puertas D01-D08. La [guia de entrega](05-paquetizacion-instalacion-y-actualizaciones.md) gobierna paquetes, instalacion local/nube e integraciones y es fuente unica del protocolo de release.

La [guia de entorno y portabilidad](04-entorno-y-portabilidad.md) contiene el procedimiento operativo, credencial local y evidencia de verificacion. El contexto agnostico de agente parte de [AGENTS.md](../AGENTS.md); Copilot tiene un adaptador en [.github/copilot-instructions.md](../.github/copilot-instructions.md).

## 1. Decisiones de arquitectura

Monorepo ligero: Angular permanece en raiz y backend/ contiene F1-F3 por capas routers -> schemas/policies -> services -> models/BD. Monolito modular PostgreSQL/ACID; navegador nunca conecta a BD, tampoco en modalidad gestionada.

F3: configuracion compartida y locks departamento -> usuarios UUID ordenados -> plan -> objetivo -> tarea -> subtarea -> solicitud; el plan serializa cambios/altas/cierre y administracion usa exclusivo. Session sin autoflush y flush explicito unen datos/version/historia/decision en una transaccion; dependencia confirma antes de responder. Progreso con fracciones/promedio por tarea/null sin datos y puntualidad civil en zona de BD. Triggers protegen originales/identidad/versiones/cierres/terminales; runtime sin DELETE ni UPDATE de historia. [Evidencia F3](03-estado-actual-y-roadmap.md#9-nucleo-operativo-f3-local).

| Area          | Decision objetivo                                                               | Restriccion                                                                                            |
| ------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Frontend      | Angular21 standalone, SPA sin SSR, SCSS y Material 3 custom                     | Node y peers del lock aprobados; no actualizacion automatica ni renovacion de D07                      |
| Interaccion   | Angular Animations, CDK drag-drop, vis-timeline                                 | Alternativa teclado al drag; Timeline de lectura/formulario                                            |
| Graficas      | Apache ECharts mediante ngx-echarts                                             | Validar peers y API con versiones del lockfile, no asumir compatibilidad por estar instalados          |
| API           | Python3.13.12 x64, FastAPI, Pydantic v2                                         | DTOs estrictos separados de modelos ORM; lock Windows313, otros SO no homologados                       |
| Persistencia  | SQLAlchemy 2.0.x sincrono, psycopg 3 y Alembic                                  | Endpoints de acceso sincrono `def` o ejecucion en threadpool; no bloquear event loop                   |
| BD            | Desarrollo 18.4/cluster 18; cliente PostgreSQL 18 local/contenedor o gestionado | Probar minor/proveedor y btree_gist; otra mayor requiere decision y homologacion, no editar PG_VERSION |
| Base objetivo | Nombre exacto ocoteAppDatabase, incluidas mayusculas                            | init-dev solo desarrollo loopback; aprovisionamiento cliente separado y autorizado                     |
| Seguridad     | Argon2id y JWT access/refresh con rotacion                                      | Sin contrasenas reversibles ni tokens en localStorage                                                  |
| Despliegue    | Reverse proxy HTTPS, SPA estatica, FastAPI y PostgreSQL privado                 | Mismo origen; la LAN no se considera confiable                                                         |
| Tema          | Tokens canonicos OCOTE/paletas M3 conservados en Angular21                     | APIs Sass publicas de la version instalada; el diseno18.2 anterior es antecedente, no otro tema         |

### Vista logica

```mermaid
flowchart LR
  Usuario[Usuario con navegador] --> SPA[Angular SPA y Material]
  SPA -->|HTTPS JSON y Bearer| API[FastAPI routers y schemas]
  API --> Auth[Autenticacion y politica de alcance]
  Auth --> Servicios[Services y reglas de negocio]
  Servicios --> ORM[SQLAlchemy y unidad transaccional]
  ORM --> PG[(PostgreSQL)]
  Servicios --> Archivos[Almacen privado de evidencias]
```

Routers autentican, validan DTO y adaptan HTTP; no calculan indicadores ni hacen commits parciales. Services autorizan por accion y recurso, aplican RN-\*, calculan metricas y controlan transaccion. Models describen persistencia y restricciones; schemas nunca exponen password_hash, jti_hash ni claves de almacenamiento. Repositorios pequenos solo cuando una consulta compartida lo justifique; no imponer un framework generico adicional.

Una Session por peticion/unidad de trabajo; commit unico despues de historia y cambios. Fallo: rollback y error uniforme. Las consultas aplican alcance antes de paginar o agregar. SQL parametrizado con ORM; sin concatenacion de filtros. API es unica autoridad: frontend solo representa permisos, no los impone.

## 2. Autenticacion, autorizacion y seguridad

### Ciclo de sesion

1. Login por HTTPS con email canonico y password. Verificar Argon2id con parametros medidos en el hardware destino; rehash al autenticar si cambian parametros. Rate limit por cuenta/IP, respuesta generica y auditoria sin secretos. No incluir password en logs de validacion.
2. Emitir access JWT de 10 minutos en JSON y refresh JWT en cookie HttpOnly, Secure, SameSite=Strict, Path=/api/v1/auth. Refresh con vencimiento absoluto de 7 dias desde el login; rotar no extiende ese limite. Cookie sin Domain, limpiada con el mismo Path/atributos.
3. Access queda solo en memoria de Angular; despues de recarga se recupera mediante refresh. Refresh nunca en JSON ni almacenamiento accesible a JavaScript. No habilitar un service worker que persista respuestas de autenticacion.
4. JWT firmado con RS256, algoritmo fijado por servidor, claves y `kid` controlados. Validar firma, `iss`, `aud`, `sub`, `iat`, `nbf`, `exp`, `jti`, `typ`, `ver`, `sid`. `typ` distingue access de refresh; `sid` es id de familia `refresh_sessions`. Tolerancia de reloj maxima 30 segundos, NTP obligatorio. Claims no sustituyen el usuario vigente de BD.
5. En cada solicitud protegida: usuario activo, rol/alcance vigente, `token_version` igual al claim `ver` y familia activa/no expirada. Access no autoriza si se revoco su sesion aunque aun no venza. Sin cache de autorizacion que retrase revocacion en MVP.
6. Refresh: verificar JWT y cookie, obtener fila de `refresh_sessions` por hash SHA-256 de jti aleatorio de al menos 256 bits y bloquearla con SELECT FOR UPDATE. Marcar usada y crear sucesora atomicamente. `family_id` se conserva y el `sid` identifica esa familia. Solo un uso puede tener exito.
7. Reutilizacion: revocar toda la familia y registrar evento; confirmar revocacion antes de devolver 401, sin que el manejador de errores la deshaga. Angular serializa refresh, incluida coordinacion entre pestanas; dos refresh simultaneos con la misma cookie se tratan como reutilizacion por seguridad.
8. Logout revoca familia; logout sin cookie valida limpia cookie y devuelve 204. Cambio de password, rol/departamento o desactivacion incrementa `users.token_version` y revoca todas las familias. No permitir desactivar o quitar rol al ultimo admin activo, ni desactivar usuario con tareas abiertas sin reasignarlas; serializar cambios de administradores para evitar dos bajas simultaneas.

F4 implementa este cliente en [session.ts](../src/app/core/session.ts): HttpClient/interceptor relativo, access/CSRF privados en memoria, restore mediante CSRF fresco/refresh/me, single-flight por pestana y Web Lock exclusivo por origen alrededor de login/refresh/logout. GET csrf usa Referer same-origin y los POST Origin del navegador; no se fabrican cabeceras prohibidas. Sin Web Locks rechaza cerrado. BroadcastChannel solo comunica cierre, nunca tokens. 401 reintenta una vez tras refresh; un segundo401 o refresh revocado limpia identidad. Logout503 conserva identidad/error; cookie expirada401 limpia estado local. Cookie y secretos no entran en storage/SPA. Guardas y visibilidad por auth/me no sustituyen politicas servidor.

Refresh usa filas con `id` propio y `family_id` comun; `sid` siempre apunta al identificador de familia, no a una fila rotada. La familia inicial se genera en el servidor al login. No se conserva el JWT completo en BD.

### CSRF, XSS y autorizacion

- Mismo origen es el despliegue obligatorio de MVP. Cookie refresh implica proteccion CSRF, no solo JWT. Verificar Origin/Referer contra origen permitido en login y comandos de autenticacion que usan cookies; peticiones sin un origen verificable no se aceptan como clientes de navegador.
- Refresh/logout requieren `X-CSRF-Token` vinculado criptograficamente a familia y expiracion. Login/refresh entregan `csrf_token`; un GET `/api/v1/auth/csrf` protegido por cookie y validacion de origen permite recuperarlo tras recarga, sin retornar credenciales. CORS no permite otros origenes. El token CSRF no autentica por si solo.
- Mutaciones de dominio requieren Bearer y JSON; no se autentican mediante cookie refresh. Angular usa texto escapado, sin HTML arbitrario de usuarios. CSP restrictiva con recursos autoalojados; no `unsafe-eval`. Evitar registros de cabeceras de autorizacion y cookies en proxy/APM.
- Politicas centralizadas implementan matriz de seccion 2 SDD, incluyendo descargas, historial y agregados. UUID dificulta enumeracion pero no reemplaza permisos. Pruebas contra IDOR, escalamiento de roles y mass assignment obligatorias.
- F1-F6 instaladas: secretos en configuracion protegida de despliegue, .env local ignorado y plantillas sin valores reales. Evolucion D09/D10: boveda cifrada en PostgreSQL y bootstrap minimo sellado externo segun seccion8; aun no implementada ni autorizada. Cifrado de backups/disco y claves separadas del respaldo siguen siendo requisitos.
- `audit_events` para accesos fallidos y administracion; `task_history` para hechos de tarea/subtarea. Cuenta de BD de migracion distinta de la cuenta runtime. Auditar acceso operativo privilegiado.

### Controles transversales y fronteras de confianza

- Threat model versionado: navegador, proxy, API, BD, archivos y operador son fronteras distintas. HTTPS y HSTS tras validar dominio/certificados; CSP restrictiva, frame-ancestors y Referrer-Policy; sin CDN obligatoria ni contenido activo en adjuntos. Cabeceras reenviadas solo desde proxies permitidos.
- Pydantic estricto/extra forbidden en comandos; allowlist de campos, filtros y orden; consultas parametrizadas. Limitar login/refresh, exportaciones y uploads por identidad/origen con valores de infraestructura medidos. 429/413 y errores no revelan consultas, rutas, secretos ni existencia ajena.
- Autorizacion rol+alcance antes de consulta, paginacion, agregacion y descarga. C no tiene analytics/exports/evaluations; contexto padre minimo en tarea, no endpoints CRUD completos. Cambios de rol invalidan sesiones de inmediato. Configuracion de permisos no se delega a flags del cliente.
- Least privilege: cuenta SO del servicio sin administrador; runtime sin DDL/CREATE/extension; migrador distinto y habilitado solo en mantenimiento; operador de backup con permisos minimos probados, sin exponer backup a API. Configuracion sensible por gestor de secretos/ACL, rotacion y plan de claves JWT/TLS con kid y ventana de transicion.
- Sin URLs remotas de evidencia ni webhooks en MVP (evitar SSRF). Escaneo antimalware y cuarentena privada antes de publicar archivos; no declarar seguro por MIME. Limpieza solo con politica aprobada, nunca borrar evidencia historica o fotos desde el CRUD.
- Dependencias bloqueadas, SBOM/licencias, analisis de vulnerabilidades y pruebas negativas de IDOR/CSRF/XSS/inyeccion/concurrencia obligatorios. Logs sanitizados, acceso y retencion aprobados; no recopilar IP/navegador sin D05. No se proclama invulnerabilidad de un superusuario.

## 3. Modelo entidad-relacion

Se conservan las14 tablas del modelo documental anterior y se agregan system_settings, priorities, horizon_types, due_date_requests y release_history:19 tablas de dominio implementadas por migraciones F1-F6, no por redactar este documento. annual_plans/annual_plan_id son nombres estables, no restricciones anuales. alembic_version es metadata tecnica:20 tablas al contarla, no una vigesima tabla de dominio ni sustituto de release_history.

```mermaid
erDiagram
  departments o|--o{ users : pertenece
  departments ||--o{ objectives : organiza
  annual_plans ||--o{ objectives : contiene
  objectives ||--o{ tasks : desglosa
  users ||--o{ tasks : responsable
  workflow_stages ||--o{ tasks : etapa
  workflow_stages ||--o{ workflow_transitions : origen
  workflow_stages ||--o{ workflow_transitions : destino
  tasks ||--o{ subtasks : contiene
  tasks ||--o{ task_history : registra
  subtasks o|--o{ task_history : detalle
  users ||--o{ task_history : actor
  tasks ||--o{ evidence_files : evidencia
  users ||--o{ evidence_files : adjunta
  users ||--o{ refresh_sessions : sesion
  annual_plans ||--o{ evaluations : mide
  departments ||--o{ evaluations : recibe
  users ||--o{ evaluations : evalua
  evaluations ||--o{ evaluation_items : congela
  tasks ||--o{ evaluation_items : referencia
  users o|--o{ audit_events : actor
  priorities ||--o{ tasks : clasifica
  horizon_types ||--o{ annual_plans : horizonte
  horizon_types ||--o{ objectives : horizonte
  users o|--o{ system_settings : modifica
  tasks ||--o{ due_date_requests : solicita
  subtasks o|--o{ due_date_requests : detalle
  users ||--o{ due_date_requests : solicitante
  users o|--o{ due_date_requests : decisor
  release_history o|--o{ release_history : reintento
```

### Convenciones de esquema

- IDs UUID generados por backend/herramienta operativa. SQLAlchemy: Uuid(as_uuid=True), String(n), Text, Date, DateTime(timezone=True), Boolean, Integer, BigInteger, Numeric, JSONB y ARRAY(String(n)); equivalen respectivamente a UUID, VARCHAR, TEXT, DATE, TIMESTAMPTZ, BOOLEAN, INT, BIGINT, NUMERIC, JSONB y ARRAY en PostgreSQL. Mapped/mapped_column y nombres estables de constraints para Alembic.
- Todos los campos de tablas siguientes son NOT NULL salvo indicacion `?`. Todos los modelos tienen PK `id UUID`; FK con ON DELETE RESTRICT y sin cascade delete del ORM. No se borran entidades de dominio en MVP.
- `M` significa `created_at TIMESTAMPTZ`, `updated_at TIMESTAMPTZ`, `version INT DEFAULT 1 CHECK(version > 0)`. Todas las tablas mutables lo incluyen. Tablas append-only tienen solo `created_at` y datos del hecho.
- Timestamps con hora de servidor UTC; `DATE` para fechas civiles. `created_at <= updated_at`. Booleanos con default explicito. Enums como VARCHAR + CHECK con exactamente los valores de la SDD, permitiendo migraciones visibles; no texto libre ni traducciones en BD.
- No guardar porcentajes actuales en tasks/objectives: se derivan. Solo evaluaciones guardan metricas historicas selladas. Contadores en respuestas se calculan con alcance y filtros identicos.
- `expected_version` y `expected_task_version` son campos de comando, no columnas. UPDATE condicionado por version y bloqueo donde corresponda; una escritura incrementa version una vez por recurso afectado.

### departments

| Columna   | Tipo / restriccion                                     |
| --------- | ------------------------------------------------------ |
| id, M     | Convenciones comunes                                   |
| code      | VARCHAR(40), UNIQUE, formato estable `[a-z][a-z0-9_]*` |
| name      | VARCHAR(120), no vacio                                 |
| is_active | BOOLEAN DEFAULT true                                   |

Indice UNIQUE(code). Desactivar exige no tener usuarios activos ni objetivos asociados a planes `draft`/`active`. No se reutiliza el codigo historico.

### users

| Columna       | Tipo / restriccion                                  |
| ------------- | --------------------------------------------------- |
| id, M         | Convenciones comunes                                |
| department_id | UUID FK departments.id, nullable solo admin/gerente |
| email         | VARCHAR(254), canonico trim + lowercase; UNIQUE     |
| display_name  | VARCHAR(120), no vacio                              |
| password_hash | TEXT, Argon2id completo, nunca serializado          |
| role          | VARCHAR(20), CHECK admin/gerente/lider/colaborador  |
| token_version | INT DEFAULT 1, CHECK > 0                            |
| is_active     | BOOLEAN DEFAULT true                                |

CHECK(role IN ('admin','gerente') OR department_id IS NOT NULL). UNIQUE(email) mas CHECK de forma canonica para impedir variantes por mayuscula; indice `(department_id, is_active)`. No se provee password por defecto: provision inicial CLI/interactiva en F2, sin secreto en repositorio; cambios administrativos fuerzan nueva credencial por mecanismo de soporte controlado, no reset por email en MVP.

### annual_plans

| Columna                 | Tipo / restriccion                                                      |
| ----------------------- | ----------------------------------------------------------------------- |
| id, M                   | Convenciones comunes                                                    |
| title                   | VARCHAR(200)                                                            |
| horizon_type            | VARCHAR(12), FK horizon_types.code; cinco valores definidos en catalogo |
| start_date, due_date    | DATE, extremos inclusivos obligatorios                                  |
| status                  | VARCHAR(12), CHECK draft/active/closed, DEFAULT draft                   |
| created_by              | UUID FK users.id                                                        |
| activated_at, closed_at | TIMESTAMPTZ ?, consistentes con status                                  |

CHECK(start_date <= due_date). CHECK: draft sin activated_at/closed_at; active con activated_at y sin closed_at; closed con ambos y closed_at >= activated_at. Indice `(start_date, due_date, status)`; sin year obligatorio, UNIQUE(year) ni exclusion de periodos entre planes. Dos planes pueden coincidir/solaparse; UUID es su identidad. Horizon_type es clasificacion, el intervalo explicito es autoridad segun RN-01.

Service valida cambios de periodo bajo bloqueo del plan y sus hijos: ningun objetivo/evaluacion existente puede quedar fuera del rango. Cambio de fechas/horizonte requiere reason y audit_events; plan cerrado es inmutable. No cambia fechas de tareas por cascada.

### workflow_stages

| Columna                            | Tipo / restriccion                        |
| ---------------------------------- | ----------------------------------------- |
| id, M                              | Convenciones comunes                      |
| code, name                         | VARCHAR(40) UNIQUE estable / VARCHAR(120) |
| position                           | INT UNIQUE, CHECK >= 0                    |
| kind                               | VARCHAR(12), CHECK open/blocked/completed |
| is_initial                         | BOOLEAN DEFAULT false                     |
| requires_evidence, requires_reason | BOOLEAN DEFAULT false                     |
| is_active                          | BOOLEAN DEFAULT true                      |

CHECK(NOT is_initial OR (kind='open' AND is_active AND NOT requires_evidence AND NOT requires_reason)); CHECK(kind <> 'completed' OR is_active). Indices unicos parciales sobre constante para `WHERE is_initial` y `WHERE kind='completed'` garantizan como maximo una inicial y una terminal. Instalacion vacia permitida sin seed. Antes de tareas/evaluaciones, admin puede construir etapas por `/workflow-stages` y aristas por `/workflow-transitions` en transacciones separadas: configuracion incompleta no es operacion habilitada. La inicial puede crearse sola, siempre abierta/activa/sin requisitos; unicidad y reglas locales siguen vigentes. `configuration-status` y comandos operativos validan el grafo completo con camino a terminal para cada etapa activa. Tras el primer uso las mutaciones no pueden dejar un grafo invalido; POST `/workflow` sigue disponible en Configuracion para cambios completos atomicos/versionados. Reordenamiento en una transaccion con unicidad diferible de position, sin estados intermedios visibles. Code/kind/is_initial no se cambian en PATCH F2; nunca se quitan las restricciones de BD.

### workflow_transitions

| Columna                    | Tipo / restriccion                                                  |
| -------------------------- | ------------------------------------------------------------------- |
| id, M                      | Convenciones comunes                                                |
| from_stage_id, to_stage_id | UUID FK workflow_stages.id                                          |
| allowed_roles              | ARRAY VARCHAR(20), no vacio, subconjunto de admin/lider/colaborador |
| is_active                  | BOOLEAN DEFAULT true                                                |

UNIQUE(from_stage_id, to_stage_id), CHECK(from_stage_id <> to_stage_id). Sin rol gerente porque su rol es de lectura operativa. Service impide origen completed, extremos inactivos en arista activa y roles duplicados incluso durante construccion. El requisito de caminos a completed se aplica al estado operativo y a mutaciones tras uso; antes del uso se permite guardar una construccion parcial sin habilitar negocio. `admin` debe incluirse en toda arista habilitada; aun admin respeta reglas de negocio y no salta aristas. Indice `(from_stage_id, is_active)`.

### objectives

| Columna              | Tipo / restriccion                                                      |
| -------------------- | ----------------------------------------------------------------------- |
| id, M                | Convenciones comunes                                                    |
| annual_plan_id       | UUID FK annual_plans.id                                                 |
| department_id        | UUID FK departments.id                                                  |
| title                | VARCHAR(200)                                                            |
| description          | TEXT DEFAULT '', maximo 10000 validado                                  |
| horizon_type         | VARCHAR(12), FK horizon_types.code; cinco valores definidos en catalogo |
| start_date, due_date | DATE, obligatorios y contenidos en el intervalo del plan                |
| created_by           | UUID FK users.id                                                        |

CHECK(start_date <= due_date). Indices `(annual_plan_id, department_id, created_at, id)` y `(annual_plan_id, start_date, due_date)`. Service garantiza contencion en padre y de start_date/original_due_date/due_date de todas sus tareas ante cambios; bloqueo y audit_events segun RN-01. Sin porcentaje persistido ni FK redundante desde tasks a departamento/plan. Titulo no unico: UUID identifica al objetivo.

### tasks

| Columna                 | Tipo / restriccion                                                                    |
| ----------------------- | ------------------------------------------------------------------------------------- |
| id, M                   | Convenciones comunes                                                                  |
| objective_id            | UUID FK objectives.id                                                                 |
| assignee_id, created_by | UUID FK users.id                                                                      |
| stage_id                | UUID FK workflow_stages.id                                                            |
| priority_id             | UUID FK priorities.id; alta sin valor resuelve normal en service, no UUID hardcodeado |
| title, description      | VARCHAR(200) / TEXT DEFAULT ''                                                        |
| start_date              | DATE                                                                                  |
| original_due_date       | DATE inmutable, copia inicial de due_date                                             |
| due_date                | DATE, vigente                                                                         |
| completed_at            | TIMESTAMPTZ ?                                                                         |

CHECK(start_date <= original_due_date AND start_date <= due_date). Indices `(objective_id, stage_id, created_at, id)`, `(assignee_id, stage_id, created_at, id)`, `(stage_id, created_at, id)`, `(original_due_date, objective_id)` y `(due_date) WHERE completed_at IS NULL`. No se persiste `punctuality_status`: cambia al pasar el tiempo sin UPDATE.

Indice adicional (priority_id, created_at, id). Service valida catalogo activo al asignar/cambiar prioridad y registra task_updated; no invalida referencias inactivas sin cambio. Valida fechas contenidas, responsable del departamento y stage.kind=completed equivalente a completed_at presente. Cierre puede ser posterior al horizonte. Reglas entre tablas via service/bloqueos, no CHECK ficticio; trigger protege original_due_date. Prioridad no afecta formulas.

### subtasks

| Columna                                 | Tipo / restriccion                                    |
| --------------------------------------- | ----------------------------------------------------- |
| id, M                                   | Convenciones comunes                                  |
| task_id                                 | UUID FK tasks.id                                      |
| title                                   | VARCHAR(200)                                          |
| start_date, original_due_date, due_date | DATE, mismas convenciones de tarea                    |
| status                                  | VARCHAR(12), CHECK pending/completed, DEFAULT pending |
| completed_at                            | TIMESTAMPTZ ?                                         |
| created_by                              | UUID FK users.id                                      |

CHECK(start_date <= original_due_date AND start_date <= due_date); CHECK((status='completed') = (completed_at IS NOT NULL)). Indice `(task_id, status, created_at, id)`. Trigger protege original_due_date. Fechas dentro de limites de padre segun RN-02; hereda responsable y alcance, no tiene `assignee_id` ni etapa. Mutaciones bloquean padre antes de hija, verifican versiones y tambien incrementan version del padre.

### task_history

| Columna                 | Tipo / restriccion                                      |
| ----------------------- | ------------------------------------------------------- |
| id, created_at          | UUID PK / TIMESTAMPTZ                                   |
| task_id                 | UUID FK tasks.id                                        |
| subtask_id              | UUID FK subtasks.id ?                                   |
| actor_id                | UUID FK users.id                                        |
| event_type              | VARCHAR(40), CHECK segun catalogo de eventos            |
| before_data, after_data | JSONB, objetos con campos cambiados; {} para lado vacio |
| reason                  | TEXT ?, obligatorio para operaciones que lo exigen      |
| request_id              | UUID                                                    |

Catalogo: `task_created`, `task_updated`, `stage_changed`, `assignment_changed`, `due_date_changed`, `schedule_changed`, `subtask_created`, `subtask_updated`, `subtask_completed`, `subtask_due_date_changed`, `subtask_schedule_changed`, `evidence_added`. El cierre de tarea usa `stage_changed` con completed_at, sin duplicar un evento de cierre. JSON registra IDs y valores previos/nuevos; subtask_id debe pertenecer a task_id, validado en service. Indices `(task_id, created_at, id)`, `(subtask_id, created_at, id)` parcial y `(request_id)`.

### evidence_files

| Columna        | Tipo / restriccion                                          |
| -------------- | ----------------------------------------------------------- |
| id, created_at | UUID PK / TIMESTAMPTZ                                       |
| task_id        | UUID FK tasks.id                                            |
| uploaded_by    | UUID FK users.id                                            |
| original_name  | VARCHAR(255), saneado y solo informativo                    |
| storage_key    | VARCHAR(32) UNIQUE, hexadecimal generado por servidor F5    |
| media_type     | VARCHAR(100), CHECK application/pdf, image/png o image/jpeg |
| size_bytes     | BIGINT CHECK entre 1 y 10485760                             |
| sha256         | CHAR(64), hexadecimal                                       |
| scan_engine    | VARCHAR(32), CHECK clamav, atestacion tecnica privada        |
| scan_version   | VARCHAR(200), no vacio, no publicado en metadata             |
| scanned_at     | TIMESTAMPTZ, CHECK <= created_at                             |

Indice `(task_id, created_at, id)`. F50004 implementa tabla/triggers append-only y runtime SELECT/INSERT. Archivo privado **fuera del checkout/releases**, ACL API/SYSTEM/Administradores o POSIX0700, no symlinks/junctions; descarga attachment/nosniff/no-store autorizada con tamano/hash y solicitud auditada. Historia conserva evidence_ids/foto de reglas/versiones. Staging privado/fsync/ClamAV loopback mantenido/rename atomico; solo limpio confirmado publica, error/desconocido/ausente503 sin fila/transicion. Compensacion de archivo nuevo tras rollback cierto; commit incierto conserva para reconciliacion autorizada, **sin job automatico implementado** ni borrado de publicados. Raiz/puerto scanner no configurados en este equipo: puerta operativa D05 pendiente. Pruebas usan dobles sinteticos identificados, no antivirus real.

### refresh_sessions

| Columna                 | Tipo / restriccion                           |
| ----------------------- | -------------------------------------------- |
| id, created_at          | UUID PK / TIMESTAMPTZ                        |
| user_id                 | UUID FK users.id                             |
| family_id               | UUID comun a las rotaciones, usado por sid   |
| jti_hash                | CHAR(64) UNIQUE                              |
| token_version           | INT CHECK > 0, version al emitir             |
| expires_at              | TIMESTAMPTZ, limite absoluto comun a familia |
| consumed_at, revoked_at | TIMESTAMPTZ ?                                |
| replaced_by_id          | UUID FK refresh_sessions.id ?, UNIQUE        |

CHECK(expires_at > created_at); replaced_by_id requiere consumed_at. Indices `(family_id)`, `(user_id, revoked_at)` y `(expires_at)`. Las filas usadas se conservan durante toda la ventana de deteccion; limpieza solo tras expiracion mas retencion aprobada. Revocacion actualiza todas las filas de familia bajo bloqueo coordinado. No hay endpoint publico de CRUD de sesiones.

### evaluations

| Columna                  | Tipo / restriccion                             |
| ------------------------ | ---------------------------------------------- |
| id, M                    | Convenciones comunes                           |
| annual_plan_id           | UUID FK annual_plans.id                        |
| department_id            | UUID FK departments.id                         |
| evaluator_id             | UUID FK users.id                               |
| period_start, period_end | DATE inclusivas                                |
| status                   | VARCHAR(12), CHECK draft/final, DEFAULT draft  |
| snapshot_at              | TIMESTAMPTZ, corte real de lectura             |
| metrics                  | JSONB con esquema versionado, estructura RN-06 |
| calculation_version      | VARCHAR(20), inicialmente `1.0`                |
| organization_timezone    | VARCHAR(100), copia de zona IANA usada         |
| summary                  | TEXT ?, 10..4000 al finalizar                  |
| finalized_at             | TIMESTAMPTZ ?                                  |

CHECK(period_start <= period_end); CHECK((status='final') = (finalized_at IS NOT NULL)); final requiere summary. UNIQUE(annual_plan_id, department_id, period_start, period_end). Exclusion GiST con `btree_gist` por igualdad de annual_plan_id/department_id y solapamiento de `daterange(period_start, period_end, '[]')`, incluyendo draft; evita carreras entre periodos solapados. Instalar extension mediante migracion autorizada. Indice `(department_id, period_end, status)`.

Service exige period_start/period_end dentro del rango del plan, no de un anio fijo; permite cruzar diciembre/enero. Metrics incluye foto de start_date/due_date/horizon_type del plan al corte. Snapshot_data de items conserva ademas el intervalo/horizonte del objetivo para explicar resultados aunque se amplien despues. Las formulas RN-06 no cambian por horizon_type.

La foto se obtiene con snapshot consistente REPEATABLE READ y filtros del actor; reintentos controlados si hay conflictos de serializacion. Insert/recalculate reemplaza items solo en draft; finalize recalcula y sella en la misma transaccion. Un trigger rechaza UPDATE/DELETE de evaluaciones final y cambios a sus items. No se incluye score subjetivo en el modelo MVP.

### evaluation_items

| Columna       | Tipo / restriccion                                |
| ------------- | ------------------------------------------------- |
| id            | UUID PK                                           |
| evaluation_id | UUID FK evaluations.id                            |
| task_id       | UUID FK tasks.id                                  |
| snapshot_data | JSONB NOT NULL, esquema segun calculation_version |

UNIQUE(evaluation_id, task_id). Cada item congela titulo/objetivo, departamento/responsable, clase/nombre de etapa, prioridad (id/code/name), horizonte (code/name), fechas original/vigente/cierre, totales de subtareas, avance sin redondeo, puntualidades, retrasos y version de tarea. Datos suficientes para explicar la foto sin nombres actuales, sin passwords/binarios ni historial completo. Cambios posteriores de catalogo no cambian la foto.

### audit_events

| Columna                 | Tipo / restriccion                                          |
| ----------------------- | ----------------------------------------------------------- |
| id, created_at          | UUID PK / TIMESTAMPTZ                                       |
| actor_id                | UUID FK users.id ?, nulo si intento no autenticado          |
| event_type              | VARCHAR(80), catalogo controlado de seguridad/configuracion |
| entity_type, entity_id  | VARCHAR(40) / UUID ?, para configuracion y evaluaciones     |
| before_data, after_data | JSONB sanitizado                                            |
| request_id              | UUID                                                        |
| outcome                 | VARCHAR(12), CHECK success/denied/failure                   |

Indices `(entity_type, entity_id, created_at, id)`, `(actor_id, created_at, id)`, `(request_id)`. No guardar passwords/tokens ni siquiera hashes de credenciales en before/after. Auditoria de mutaciones exitosas comparte transaccion; eventos de seguridad fallidos usan canal/transaccion independiente y no alteran datos de negocio. No se incluye navegador/IP por defecto hasta aprobar privacidad/retencion.

### system_settings

| Columna    | Tipo / restriccion                                                                                   |
| ---------- | ---------------------------------------------------------------------------------------------------- |
| id, M      | Convenciones comunes                                                                                 |
| key        | VARCHAR(64) UNIQUE; CHECK organization_name/organization_timezone/evidence_max_bytes/export_max_rows |
| value      | JSONB escalar, sin null; tipo/rango segun clave                                                      |
| updated_by | UUID FK users.id ?, null solo bootstrap con actor operacional externo registrado                     |

UNIQUE(key). CHECK dependiente de key: nombre JSON string 1..160; zona string 1..100; evidence/export JSON number entero 1..10485760 / 1..10000. Pydantic valida enteros sin coercion y pertenencia a zona IANA instalada; validacion numerica SQL con CASE por jsonb_typeof para no castear texto arbitrario. F2 no inserta valores: admin crea explicitamente las cuatro claves mediante POST /settings; 10485760/5000 son referencias previas, no defaults sembrados. No secretos, claves libres ni override env. Admin cambia value con reason/version, lock global exclusivo y audit_events en misma transaccion; nunca DELETE runtime. Zona bloqueada tras primera tarea/evaluacion. Cada request operacional lee bajo lock compartido; sin cache invalida. Tipos/politica de edicion son codigo, no columnas editables.

### priorities

| Columna   | Tipo / restriccion                                       |
| --------- | -------------------------------------------------------- |
| id, M     | Convenciones comunes                                     |
| code      | VARCHAR(40) UNIQUE, patron estable como departments.code |
| name      | VARCHAR(120), no vacio                                   |
| position  | INT >= 0, UNIQUE DEFERRABLE INITIALLY DEFERRED           |
| is_active | BOOLEAN DEFAULT true                                     |

CHECK(code <> 'normal' OR is_active). No seed low/normal/high: admin crea prioridades explicitamente; normal activa es requisito de configuracion completa, sin etiqueta/posicion inventada. Admin agrega/renombra/reordena/desactiva sin borrar ni cambiar code. UNIQUE(position) diferible. FK tasks.priority_id RESTRICT en F3. Desactivar no reasigna tareas existentes, impide nuevas selecciones; cambio de prioridad en tarea abierta requiere version e historia. Lock global exclusivo en catalogo, compartido en operacion; eventos en audit_events. No prioridad por subtarea ni orden automatico por urgencia.

### horizon_types

| Columna   | Tipo / restriccion                                                   |
| --------- | -------------------------------------------------------------------- |
| id, M     | Convenciones comunes                                                 |
| code      | VARCHAR(12) UNIQUE; CHECK annual/semiannual/quarterly/monthly/custom |
| name      | VARCHAR(120), no vacio                                               |
| position  | INT >= 0, UNIQUE DEFERRABLE INITIALLY DEFERRED                       |
| is_active | BOOLEAN DEFAULT true                                                 |

CHECK(code <> 'custom' OR is_active). F2 no crea filas: admin introduce explicitamente exactamente los cinco codes RN-01 por POST /horizon-types, eligiendo etiquetas/posiciones; no puede inventar otro code ni borrar/renombrar los existentes. INSERT runtime queda limitado por CHECK/UNIQUE y autorizacion admin; UPDATE solo nombre/orden/activo con lock exclusivo, version/motivo/auditoria, nunca DELETE. FK annual_plans.horizon_type/objectives.horizon_type referencia code UNIQUE en F3. No duracion rigida, formulas o JSON de plantillas ejecutables. Horizonte inactivo puede mantenerse en registros previos, nunca elegirse como nuevo code. Ampliar cinco semanticas exige revision de contrato.

### due_date_requests

| Columna                              | Tipo / restriccion                                                      |
| ------------------------------------ | ----------------------------------------------------------------------- |
| id, M                                | Convenciones comunes                                                    |
| task_id                              | UUID FK tasks.id                                                        |
| subtask_id                           | UUID FK subtasks.id ?, null significa destino tarea                     |
| requested_by                         | UUID FK users.id                                                        |
| proposed_due_date, previous_due_date | DATE, propuesta y valor vigente al solicitar                            |
| task_version_at_request              | INT CHECK > 0, copia de tasks.version                                   |
| subtask_version_at_request           | INT ?, CHECK > 0 cuando presente                                        |
| reason                               | TEXT, 10..2000                                                          |
| status                               | VARCHAR(12), CHECK pending/approved/rejected/cancelled, DEFAULT pending |
| decided_by                           | UUID FK users.id ?                                                      |
| decision_reason                      | TEXT ?, 10..2000 cuando presente                                        |
| decided_at                           | TIMESTAMPTZ ?                                                           |

CHECK: subtask_id y subtask_version_at_request ambos nulos o ambos presentes; propuesta distinta de anterior; pending sin datos de decision, terminal exige los tres y decided_at >= created_at; approved exige decided_by <> requested_by. UNIQUE parcial(task_id) WHERE status='pending' AND subtask_id IS NULL; UNIQUE parcial(subtask_id) WHERE status='pending' AND subtask_id IS NOT NULL. Indices (status, created_at, id), (task_id, created_at, id), (requested_by, created_at, id). Service valida hija pertenece a task, destino abierto/plan activo, permisos actuales y contencion. Propuesta es inmutable; solo decision terminal, protegida por trigger/privilegios. No borra solicitudes pendientes obsoletas: 409 al aprobar y requiere cancelar/rechazar. Orden de lock: config, usuarios, plan, objetivo, tarea, subtarea, solicitud. Alta/decision van a audit_events; aprobar ademas produce exactamente el evento de fecha correspondiente en task_history, en misma transaccion. Admin/gerente solicitan/deciden, lider solicita/cancela propia en departamento; sin autoaprobacion.

### release_history

| Columna                          | Tipo / restriccion                                                                          |
| -------------------------------- | ------------------------------------------------------------------------------------------- |
| id, M                            | UUID del intento, generado antes de conectar, convenciones comunes                          |
| retry_of_id                      | UUID FK release_history.id ?, CHECK distinto de id                                          |
| application_version              | VARCHAR(40), version del artefacto, no unica                                                |
| artifact_sha256, manifest_sha256 | CHAR(64), hexadecimal                                                                       |
| source_revision                  | VARCHAR(128) ?, null solo base virgen confirmada sin alembic_version                        |
| target_revision                  | VARCHAR(128), head exacta del manifest                                                      |
| operator_ref                     | VARCHAR(120), identidad operativa sanitizada, no credencial ni FK a usuario aun inexistente |
| deployment_mode                  | VARCHAR(16), CHECK local/managed                                                            |
| phase                            | VARCHAR(24), CHECK preflight/backup/migration/seeds/validation/reopening/complete           |
| status                           | VARCHAR(12), CHECK running/succeeded/failed/aborted, DEFAULT running                        |
| backup_manifest_sha256           | CHAR(64) ?, sin ubicacion sensible ni claves                                                |
| backup_verified_at               | TIMESTAMPTZ ?, evidencia de restore aislado                                                 |
| finished_at                      | TIMESTAMPTZ ?                                                                               |
| result_code                      | VARCHAR(64) ?, catalogo sanitizado de resultado, sin stack ni DSN                           |
| request_id                       | UUID UNIQUE, correlacion con bitacora externa                                               |

Indices (created_at, id), (application_version, created_at), (retry_of_id); checks hex de hashes, finished_at >= created_at, status running sin finished_at/result_code y terminal con ambos; succeeded exige phase complete y backup_verified_at/hash para actualizacion de base existente. Una instalacion vacia registra BACKUP_NOT_APPLICABLE en bitacora, nunca backup inventado; el valor null de source_revision no se usa para saltarse copia de una base con datos. Backup_verified_at requiere hash y no es anterior a created_at. Identidad, hashes y revisiones quedan inmutables tras INSERT; version/locks protegen avances running, terminal inmutable. Reintento es fila nueva con retry_of_id, no borrar/fingir intento anterior.

Solo rol operativo de release puede INSERT y avanzar columnas de estado mientras running; runtime solo SELECT sanitizado para admin. Eventos de avance append-only en bitacora externa y audit_events cuando disponible; permisos/trigger impiden reescribir terminales. release_history registra intentos/aprobacion/evidencia via request_id; alembic_version indica solo esquema vigente. Antes de que exista la tabla, caida de BD o fallo de migracion inicial: bitacora externa protegida es autoridad del intento. Se incorpora fielmente al recuperarse, con timestamps originales y request_id UNIQUE, sin inventar exito; no se exige insertar contra esquema incompatible. Si restore vuelve atras la propia tabla, reconciliar intentos desde esa bitacora antes de reabrir.

## 4. Integridad, consultas y migraciones

- CHECK/FK/UNIQUE/exclusion cubren integridad local. Services bajo bloqueo cubren pertenencia, roles, reglas de etapa, planes, intervalos padre-hija y existencia de etapa inicial/terminal. Triggers protegen fecha original, append-only y fotos finales frente a modificaciones accidentales fuera del ORM. No se promete que un CHECK consulte otras tablas.
- Orden de bloqueos de dominio: control de configuracion, departamentos por UUID, usuarios afectados por UUID, planes por UUID, objetivos por UUID, tareas por UUID y subtareas por UUID; cada comando toma solo las filas necesarias, siempre en ese orden. Configuracion de usuarios/departamentos coordina bloqueo con asignacion/creacion para que no se asigne a usuarios inactivos. Probar carreras, no solo validaciones secuenciales.
- Workflow, roles, parametros, prioridades y horizontes usan advisory transaccional global exclusivo; operacion toma el mismo compartido antes de leer configuracion/autorizar. Bootstrap usa exclusivo. Mantener orden completo antes de fila solicitud. Release usa lock operativo persistente distinto en conexion dedicada directa, no lock transaccional liberado por cada revision ni conexion del pool. Asignaciones bloquean usuarios antes de plan/tarea; si no se puede conservar orden, reiniciar transaccion.
- Consultas de metricas agregan subtareas por task_id antes de unirlas a tareas para no multiplicar denominadores. Evitar N+1 mediante carga explicita. Indices se validan con EXPLAIN y datos de volumen acordado, no se agregan sin medir.
- Migraciones Alembic versionadas/revisadas, sin create_all. F2 crea tablas/constraints vacias, bootstrap del primer admin por CLI y configuracion explicita de catalogos/parametros mediante API autenticada; no seeds. Futuras releases solo incorporan seeds por code/key si aprobados, sin pisar datos. Auditoria externa cubre etapa anterior a users/audit_events; CLI de bootstrap deja primer audit transaccional.
- Campos de evidencia y JSONB tienen contratos versionados y validacion Pydantic, no son un escape a la definicion del dominio. Limite de peticion JSON 1 MiB; evidencias con limite dedicado en proxy y API.

### Actualizaciones del cliente y cambios de esquema

Toda release sigue la [guia de entrega, seccion 7](05-paquetizacion-instalacion-y-actualizaciones.md#7-actualizacion-controlada): mantenimiento, backup automatico y restore aislado, Alembic/seeds, integridad/smoke y reapertura o contingencia. init-dev no es actualizador. release_history y bitacora externa registran cada intento.

- DDL exclusivamente en revisiones Alembic bajo backend/alembic/versions y Git. SQLAlchemy describe modelos; autogenerate es borrador a revisar, no detecta renombres ni protege datos por si mismo. Prohibidos cambios manuales no versionados, create_all y stamp head para ocultar divergencias.
- Una sola head por release, revision esperada y revisiones origen compatibles en su manifest inmutable. En el artefacto validado, `alembic upgrade head` aplica solo pendientes; la tabla alembic_version hace idempotente la invocacion, no vuelve idempotente cualquier SQL arbitrario. Se rechazan heads multiples, esquema desconocido o release incorrecta.
- PostgreSQL DDL transaccional por revision donde aplique; fallos revierten la revision en curso pero no se presume rollback de revisiones ya confirmadas. CREATE INDEX CONCURRENTLY y otros pasos no transaccionales exigen plan separado, deteccion de estado parcial y reanudacion probada.
- Expand/backfill/validate/contract: agregar primero columnas nullable o estructuras compatibles, backfill por lotes reanudables con claves estables, verificar datos y aplicar restricciones solo al final. Para NOT NULL: completar nulos y validar CHECK antes de SET NOT NULL. Renombrados: campos nuevos/compatibilidad antes de retirar viejos; tipos: columna paralela y conversion validada sin truncamientos. Contract solo en release posterior cuando no queden consumidores antiguos y exista aprobacion de retencion.
- Para una hipotetica instalacion legacy con year: agregar start_date/due_date/horizon_type inicialmente nullable, derivar annual y fechas calendario solo de year valido, conservar IDs/FK y auditar decisiones; objectives hereda rango del plan solo cuando falte y sea compatible con todas sus tareas. Resolver excepciones antes de endurecer y retirar unicidad anual. No ejecutar este backfill en esta sesion: no existen tablas legacy implementadas.
- Nunca reescribir fechas originales, IDs, task_history, audit_events ni fotos finales como efecto de un seed/upgrade. Cambios al esquema de bitacoras son aditivos, sin alterar sus hechos; correcciones de negocio son eventos nuevos autorizados. Comparar integridad referencial y evidencia de auditoria antes/despues.
- Downgrade no es seguro por definicion: solo con reversion probada, datos compatibles y aprobacion explicita; preferir fix-forward. Si se requiere restore, preservar estado fallido y recuperar en destino aislado con validacion y cambio controlado de conexion, no sobrescribir data/ ni restaurar silenciosamente sobre la base cliente. Tras nuevas escrituras puede haber perdida al volver a un backup: detener y reconciliar, nunca prometer rollback sin perdida automatico.

## 5. Organizacion objetivo del proyecto

Leyenda: Angular F4-F6, backend F1-F3/F5/F6, docs/, scripts/ e instrucciones existen. database/ es local/ignorado; deploy/ sigue objetivo F7. Arbol simplificado, no orden para crear carpetas futuras.

```text
ocoteApp/
  AGENTS.md
  .github/
    copilot-instructions.md
  .env.example
  .gitattributes
  .gitignore
  angular.json
  package.json
  package-lock.json
  tsconfig*.json
  public/
    fonts/                   [fuentes locales y licencias]
    ocote-mark.svg
  proxy.conf.json            [solo desarrollo loopback]
  src/
    main.ts
    index.html
    styles.scss
    _ocote-tokens.scss
    _ocote-palettes.scss
    app/
      app.component.*
      app.config.ts
      app.routes.ts
      core/                  [F4: sesion, permisos, HTTP, problemas sanitizados]
      shared/                [F4: controles y estados comunes]
      auth/                  [F4: login/perfil]
      admin/                 [F4: configuracion/recursos/grafo atomico]
      operations/            [F4: planes/objetivos/tareas/solicitudes/historia]
      shell.ts               [F4: navegacion por permisos]
  backend/                   [F1 en adelante]
    pyproject.toml
    requirements.lock
    .env.example
    alembic.ini
    alembic/
      env.py
      versions/
    app/
      main.py
      core/                  [config, security, policies, errors]
      db/                    [engine, session, metadata]
      routers/               [API /api/v1]
      schemas/               [DTOs Pydantic]
      services/              [reglas, transacciones y metricas]
      models/                [SQLAlchemy]
    tests/                   [suites tecnicas/identidad/operaciones existentes]
  deploy/                    [objetivo F7, no existe actualmente]
  scripts/
    init-dev.sh              [entrada de retoma y resumen local]
    db-start.sh              [helper local idempotente]
    db-start.test.cjs         [pruebas aisladas con mocks]
  database/                  [contenido local, no distribuido por Git]
    postgres/bin/            [PostgreSQL 18.4 Windows]
    data/                    [cluster inicializado, PG_VERSION=18]
    logs/                    [postgres.log]
  docs/
    01-spec-driven-development.md
    02-arquitectura.md
    03-estado-actual-y-roadmap.md
    04-entorno-y-portabilidad.md
    05-paquetizacion-instalacion-y-actualizaciones.md
```

No guardar binarios PostgreSQL, data, logs, evidencias, `.env`, `.venv` ni backups en Git. La convencion de desarrollo es database/ dentro del workspace pero ignorada: un clon no la reconstruye. Para produccion se recomienda almacenamiento fuera del checkout. La guia operativa define aprovisionamiento manual y restauracion sin sobrescribir data existente.

F4 carga shell/paginas standalone lazy y usa formularios reactivos Material con campos allowlist, fechas civiles estrictas y comandos especificos con versiones. No hay JSON ejecutable ni editor de roles/formulas.409 conserva valores/bloquea reenvio hasta descartar/recargar; problem+json se traduce por codigo, nunca muestra detail/SQL/entradas, request_id restringido. Las tablas F4-F6 reutilizan [Pagination/Pager](../src/app/shared/pager.ts): limit5 inicial, selector5/10/20/50 y cursores primera/anterior/siguiente; cada pagina conserva filtros/carga y acepta el cursor tras respuesta exitosa. Tamano/filtros reinician el historial local, sin conteos ficticios. Pickers/reordenamientos recorren todas las paginas autorizadas mediante Api.all(limit100), sin inventar catalogos. Kanban conserva limit25 por carril; listas de historia/evidencia no cambian. C solo consulta tareas/contexto minimo; G no recibe accion de mover etapa. Progreso/puntualidades provienen del servidor, originales nunca forman parte de comandos. Texto escapado; evidencia F5 selecciona IDs verificados de misma tarea, con diagnostico vacio/configuracion y requisito obligatorio.

F6 agrega rutas lazy /analitica y /evaluaciones: ECharts con tokens/tablas equivalentes, comparacion departamental/tendencia mensual, filtros/cortes/denominador y fotos capturadas. REPEATABLE READ por peticion, no corte unico entre endpoints;10000 tareas/1200 meses maximos,413 sin truncar. Borrador solo se recalcula por comando explicito y finalize recalcula/sella; ambos exigen version. Final/items protegidos por triggers e intervalos no solapados mediante GiST incluso en draft. Exports materializados con limite BD+1/16MiB, CSV seguro, contexto/conclusion/metrics congelados y auditoria independiente fail-closed; transaccion termina antes de transporte. C sin modulos/reportes, L solo departamento/finales; A/G gestionan evaluaciones. [Contratos implementados](01-spec-driven-development.md#precisiones-f6-implementadas).

## 6. Despliegue local y PostgreSQL gestionado

```mermaid
flowchart TB
  Browser[Navegador en red corporativa] -->|HTTPS 443| Proxy[Proxy TLS y archivos dist Angular]
  Proxy -->|/api/v1| Backend[FastAPI en interfaz privada]
  Backend -->|Red privada 5432| DB[(PostgreSQL 18 y almacenamiento persistente)]
  Backend --> Files[Volumen privado de evidencias]
  DB --> Backup[Backups cifrados fuera del host]
  Files --> Backup
```

- Desarrollo comprobado: PG18.4 Windows, database/postgres/bin, cluster18 database/data, logs database/logs,127.0.0.1:5432/ocoteAppDatabase. Head20261125_0005/19 tablas de dominio/20 contando Alembic y seis releases terminales; roles separados, migracion/no-op/backups/restores/grants en [F6](03-estado-actual-y-roadmap.md#17-analitica-evaluaciones-y-exports-f6-local-2026-11-25). ocote/bootstrap/datos/configuracion previos conservados; evidencia/evaluaciones/items vacios al cierre. CREATE temporal migrador autorizado solo para btree_gist y revocado. No homologacion productiva ni scanner real aprobado.
- Arranque/verificacion: `bash scripts/init-dev.sh` y luego `bash scripts/init-dev.sh --check`. Delega en db-start.sh: valida pg_ctl status, pg_isready, version mayor y SHOW data_directory antes de consultar/crear ocoteAppDatabase con mayusculas exactas. Nunca hace initdb, migrations/seeds, reset, stop ni configuracion persistente. Solo al arrancar fija loopback/puerto; init-dev muestra estado de backend/.venv, backend/alembic y node_modules.
- Produccion in-house (D06 pendiente): portable bajo usuario dedicado o contenedor con volumen persistente; FastAPI separado y proxy sirviendo `dist/ocote-app/browser` segun salida verificada del build. SPA fallback a index.html solo fuera de `/api`; errores API no devuelven HTML. Validar version minor soportada y parcheada antes de desplegar.
- `initdb` solo para una instalacion nueva sin cluster, mediante decision explicita del operador; jamas para reparar una falla de arranque. Portable no significa copiar data mientras el servidor esta activo ni incluir la BD en Angular.
- Migrar entre equipos/SO usa `pg_dump` formato custom y `pg_restore`, roles/configuracion documentados y misma version mayor compatible. Binarios nativos no son portables entre sistemas operativos; respaldos logicos si. Upgrade mayor requiere procedimiento probado, no cambiar imagen sobre el volumen.
- Exponer solo HTTPS; PostgreSQL escucha interfaz privada/local, `pg_hba.conf` restringido con SCRAM, sin `trust`. TLS en conexion BD si cruza host. Backend no escucha publicamente salvo proxy controlado.
- Desarrollo: Angular dev server con proxy `/api` a FastAPI, manteniendo origen unico; secure cookies mediante HTTPS local en pruebas integrales. No introducir una excepcion insecure que pueda llegar a produccion.

### Modalidad gestionada remota

- Mismo proxy/origen y servicios; solo cambia endpoint privado de BD. PostgreSQL 18 y btree_gist disponibles/verificados en proveedor; no prometer soporte de proveedor especifico. TLS sslmode=verify-full, CA confiable/rotacion y hostname, sin downgrade a require/prefer ni IP que rompa validacion. Firewall/VPN/allowlist de salida del backend; nada de 0.0.0.0/0 ni acceso del navegador.
- Runtime: pool_size/max_overflow acotados, pool_timeout y statement/lock/idle-in-transaction timeouts definidos por carga/proveedor; suma de procesos\*(pool_size+max_overflow) deja reserva para administracion/migracion. pool_pre_ping y recuperacion de conexiones probados. No fijar numeros de produccion sin capacidad acordada.
- Migrador/lock de release/backup usan endpoint directo y conexion dedicada, no pool transaccional PgBouncer; probar psycopg/prepared statements si se introduce pooler. No pasar superusuario al backend; DBA instala/autoriza btree_gist si rol migrador no puede. DSN runtime y migracion separados y secretos fuera de tablas.
- Backup automatico/PITR del proveedor complementa, no sustituye, el gate por release: pg_dump logico portable y restore aislado con evidencias incluidas. Copia de evidencias/CA/config y prueba de exportacion al abandonar proveedor. Region/residencia, mantenimiento/failover, cuotas/coste, retencion y RPO/RTO requieren aprobacion D05/D06. Fallo de conectividad mantiene mantenimiento, nunca apunta a otra BD para sortearlo.
- No ejecutar init-dev ni comandos pg_ctl/SHOW data_directory del helper contra nube. Instalacion y checklist especificas en guia de entrega; F1/F7 deben probar ambas modalidades antes de anunciar soporte operativo.

### Operacion y recuperacion

Base D05/D06 aprobada2026-11-24: RPO <=24 h/RTO <=4 h objetivos, no SLA; backups diarios/por release, retencion minima30 dias y restore mensual/por release. Responsable LUIS ANGEL VALLEJO - DESARROLLADOR; excepcion sin suplente hasta2026-12-24 extendida a F6 local/sintetico, sin responsable suspender operaciones. Privacidad/cuarentena/escaneo fail-closed antes de habilitar cargas/cifrado/custodia en [guia05,seccion3.1](05-paquetizacion-instalacion-y-actualizaciones.md#31-base-aprobada-de-privacidad-y-recuperacion-d05d06). Adaptador privado/ClamAV implementado; scanner/configuracion reales, scheduler/cifrado/copia off-host pendientes, sin datos reales autorizados. Restore mismo cluster no demuestra recuperacion de host/carga/RPO/RTO productivos.

Respaldar BD y evidencias como conjunto consistente: pausar escrituras durante la captura MVP, `pg_dump` y manifest de archivos/hash, claves/configuracion protegidas por separado. Restore en entorno aislado con comprobacion de FK, revision Alembic, conteos, archivos y login; conservar evidencia de duracion y resultado. Volumen persistente no equivale a backup y un backup sin prueba de restore no satisface DoD.

Salud F1 implementada: GET `/api/v1/health/live` minimo sin BD; GET `/api/v1/health/ready` exige X-Health-Token (403 si falta/es incorrecto), 200 con base/head compatibles o 503 por fallo/revision/mantenimiento. Logs sanitizados con request_id, duracion y codigo. Ready no demuestra scanner/almacen operativo: F5 los verifica por solicitud y falla cerrado. Monitorizacion continua de almacenamiento/errores/latencia/conexiones/espacio/ultimo backup/TLS y alertas con responsable pendientes, no se afirman implementadas.

## 7. Verificacion arquitectonica antes de produccion

- Pruebas unitarias de formulas y politicas; integracion real PostgreSQL de constraints, transacciones, concurrencia, migraciones y restauracion. SQLite no reemplaza ARRAY, JSONB, GiST, bloqueos ni semantica de PostgreSQL.
- Contratos OpenAPI para campos read-only, strict validation y errores; pruebas E2E por cada rol, incluidos accesos negativos a evidencia, metricas e historia.
- Prototipo de compatibilidad Angular/Material/CDK, ngx-echarts/ECharts y vis-timeline con build produccion ejecutados en F1 como fixture sintetica de pruebas; no UI funcional ni tema OCOTE homologados. Angular 18 sin soporte y 61 alertas npm bajo aceptaciones temporales separadas hasta 2026-12-24 solo local/sintetico; no sustituyen remediacion ni aprobacion productiva. Actualizaciones requieren autorizacion y nuevas pruebas.
- Validacion visual y accesible de Material, Kanban, Timeline y ECharts con tokens de la SDD. Automatizacion de contraste no reemplaza evaluacion de foco, teclado ni lectores de pantalla.
- Revision de amenazas: robo/reuso refresh, CSRF, XSS, IDOR, escalamiento, uploads, borrado de auditoria y perdida de volumen. D07 bloquea produccion sin resolver politica de soporte de Angular 18.

## 8. Arquitectura empresarial proyectada

Solo diseno RF-16..35/RN-08..20/D09..16, sin nuevas tablas ni servicios instalados. Base inmutable de partida: head20261125_0005,19 tablas dominio/20 contando Alembic. [Contratos funcionales y formularios](01-spec-driven-development.md#8-evolucion-empresarial-propuesta), [secuencia/autorizaciones](03-estado-actual-y-roadmap.md#18-evolucion-empresarial-documental) y [protocolo futuro de entrega](05-paquetizacion-instalacion-y-actualizaciones.md#9-entrega-empresarial-sin-archivos-operativos) gobiernan esta extension. Se conserva monolito modular; workers y agente son procesos con fronteras de privilegio, no una exigencia de microservicios ni nueva dependencia instalada.

### Configuracion Total en BD y raiz de confianza

```mermaid
flowchart LR
  Operador[Operador local autorizado] --> Wizard[Wizard temporal HTTPS]
  Wizard --> Supervisor[Instalador y supervisor acotado]
  Supervisor --> Bootstrap[Conexion sellada y raiz en almacen SO]
  Bootstrap --> PG[(PostgreSQL privado)]
  PG --> API[Monolito API y politicas]
  API --> SPA[Angular por mismo origen]
  API --> Outbox[Outbox en misma transaccion]
  Outbox --> Worker[Worker con lease y alcance]
  Worker --> Conectores[Adaptadores tipados y egress permitido]
  API --> Jobs[Solicitud operativa autenticada]
  Jobs --> Agente[Agente de operaciones sin shell libre]
  Agente --> Release[Protocolo de release y restore aislado]
```

La unica configuracion externa es un registro generado y sellado por instalador/almacen SO: identidad de instancia, destino PG (host/puerto/nombre/SSL/CA inicial), credenciales independientes para alcanzar PG por servicio y referencia MASTER_ENCRYPTION_KEY. API solo recibe acceso runtime; migrador/backup viven bajo identidades SO y permisos separados. La raiz se genera automaticamente, nunca se deriva de la credencial local publica ni se guarda en PostgreSQL. Elegir otra BD exige mantenimiento/captura/restore y switchover aprobado: no modificar DSN en caliente ni usar otra base ante error. El wizard es canal privilegiado temporal autenticado, no panel publico accesible por no haber usuarios.

Al conectar se obtiene revision compatible y configuracion tipada de PostgreSQL, incluidas politicas de seguridad, origen HTTPS, claves JWT/certificados de servicio cifrados, limites, flags, branding e integraciones. Proxy/servicios consumen por IPC autenticado la configuracion desde supervisor; si requieren PEM, se materializa automaticamente con ACL, reemplazo atomico y eliminacion segura de temporales. Eso no habilita archivos sueltos editables por el cliente. Binarios, datos PG, evidencia y respaldos siguen siendo archivos/objetos persistentes. Para la primera pantalla TLS sin BD, instalador genera identidad/certificado temporal local o usa identidad SO homologada; solo sirve al canal local emparejado, no aprueba un certificado productivo.

Registry de claves, DTO, algoritmos, proveedores y rangos forma parte del paquete firmado. La BD guarda valores, no plugins ejecutables ni roles/formulas configurables. Configuracion combinada se valida/guarda en una transaccion con revision global, expected_version y auditoria sanitizada; los cuatro settings F2 conservan claves/semantica y autoridad, no se duplican en JSON de conectores. organization_profiles guarda branding, no un segundo organization_name/timezone. Cada request/job lee revision vigente antes de autorizar, obtiene snapshot de configuracion y lo conserva durante la unidad de trabajo. NOTIFY/IPC acelera invalidacion, pero comprobacion de revision/fail-closed evita que perdida de aviso o worker atrasado aplique permisos revocados. No cache indefinida ni mezcla de versiones. Cambio de origen/certificado se aplica mediante transicion supervisada que drena conexiones y revoca/revalida sesiones; cambio de origen no fabrica Origin/Referer ni relaja cookies.

No se borra el .env actual ni se cambia su precedencia en esta sesion. F7 futura debe importar solo valores existentes explicitamente aprobados, cifrar secretos, comparar comportamiento y confirmar cambio de autoridad atomico. Una clave migrada no tiene fallback a .env; ausencia/invalidez bloquea, nunca regresa silenciosamente a una version vieja. Valores que faltan requieren operador, sin seeds/defaults de negocio. La seguridad fija de RN-03/RN-06/RN-07 y limites duros siempre prevalece sobre flags.

### Boveda y ciclo criptografico

AEAD AES-256-GCM por biblioteca mantenida; DEK aleatoria por version/proposito, cifrada por raiz KEK del almacen SO. encrypted_secrets contiene ciphertext/nonce96/tag128, key_version_id y AAD de instancia/secret_id/proposito/version; UNIQUE(key_version_id,nonce), validacion de formato y autenticacion antes de usar. secret_key_versions guarda solo DEK envuelta, wrapping_nonce/tag, algoritmo y referencia de raiz/epoch, nunca KEK/DEK en claro. Nonces nuevos y no reutilizados por clave tambien al restaurar; no rollback de contadores/estado criptografico sobre claves en uso. Implementacion debe demostrar unicidad/rotacion con pruebas de biblioteca, no construir cifrador propio.

Alta/reemplazo produce version de secreto nueva e inmutable; referencias se cambian atomicamente con config_revision y audit_event sin contenido secreto. GET de negocio no retorna ciphertext ni metadatos criptograficos; solo estado/rotated_at/version. No endpoint de desencriptacion generico; resolver por proposito permitido dentro del adaptador. Passwords de usuarios, api_keys y tokens verificables se hashean, no se meten reversiblemente en boveda. La boveda protege robo de dump, no compromiso del proceso autorizado/SO, ni sustituye RBAC/ACL/TLS. Catalogar quien puede usar cada secreto y reducir memoria/logs/core dumps.

Rotar credencial externa requiere validar version nueva, activar referencia, retirar credencial anterior en proveedor y probar consumidores/reintentos. Rotar raiz genera epoch nuevo y nuevas DEK/versiones cifradas, verifica lectura bajo mantenimiento y cambia referencias por lotes reanudables sin modificar ciphertext historico. Raices antiguas permanecen selladas solo mientras las requieran respaldos/historia conforme custodia, no se eliminan por completar un job. Fallo conserva referencia anterior y mantenimiento cuando no sea posible consistencia; nunca rehace secretos por no poder descifrar. Dump cifrado, registro de versiones y claves por canal separado son necesarios: prueba de restore en host aislado incluye bootstrap, claves de recuperacion y secretos funcionales de sandbox. Perder BD o raiz no se resuelve con reset de admin.

### Conectores, trabajos e identidad tecnica

Adaptador por tipo/proveedor implementado y firmado con operaciones permitidas (test/read/write especifica), DTO por proveedor y politica egress compartida. Ninguna URL/config habilita fetch arbitrario. DNS/IP se revalidan en cada intento, sin redirects y con excepcion privada exacta por host/puerto/protocolo aprobada y auditada; CA/hostname, timeouts/bytes/cuotas tambien en pruebas. Configuracion puede desactivarse sin eliminar recursos historicos: evidence_files debe resolver storage_config_id y version capturados, no apuntar todo al proveedor activo actual. Migrar objetos exige copia/hash/lectura/backup antes de cambiar referencia operativa; no mover ni borrar originales por un toggle.

Outbox: service muta dominio+historia+audit+evento en misma transaccion. Worker reclama lote acotado mediante FOR UPDATE SKIP LOCKED en transaccion corta, lease_owner/token/lease_until y fencing token impiden finalizar un lease viejo. Red fuera de transaccion de dominio; timeout/no respuesta es ambiguo, usar event_id/idempotency_key del proveedor. Reintento at-least-once, dedup por destino/evento y dead-letter tras presupuesto agotado; sin prometer exactly-once. Antes de cada envio revalidar usuario/servicio/regla/configuracion/alcance vigentes; baja de usuario no deja datos listos para enviar. Estado job terminal no se reescribe: retry es nuevo intento ligado. Fallo de proveedor no revierte tarea; fallo de insertar outbox si la regla es obligatoria si revierte mutacion completa.

api_keys autentica service_principal con scopes/department_ids acotados, sin refresh humano ni rol admin. Un grant no evita politicas de tarea/cierre/version. Desde F9 para recurrencia se proyecta actor_service_id nullable y actor_kind en task_history/audit_events, por revision expand/validate; F11 reutiliza esa identidad para API externa. Hechos antiguos y actor_id originales intactos; nuevos eventos humanos usan solo actor_id, tecnicos solo actor_service_id, no autenticados solo audit_events con actor_kind=anonymous y ambos null. El job registra ademas owner_user_id delegante y revalida interseccion de sus permisos vigentes con los del servicio, no atribuye ejecucion humana ficticia. CHECK de exclusividad/trigger y FK RESTRICT, sin reescribir historia. Cambiar nulabilidad para nuevos eventos tecnicos no permite editar eventos existentes. Normalizar identidad en politica antes de acceso, no un bypass por header de key.

SSO usa librerias OIDC/SAML/LDAP mantenidas; external_identities liga issuer/subject estable a users existente tras vinculo seguro. Nuevos callbacks futuros /api/v1/auth/sso/{config_id}/start y /callback son contratos de protocolo: state/nonce/PKCE/SAML correlation de un uso, sin aceptar configuracion desde callback; se convierten en sesion OCOTE. Para SAML POST cross-site, la excepcion de CSRF se limita a ese endpoint autenticado por asercion/correlacion, no elimina Origin/CSRF del resto ni cambia SameSite/HttpOnly de refresh. Si navegador/politica impiden el flujo, bloquear homologacion, no reducir seguridad. LDAP nunca envuelve password en logs ni la persiste. Descubrimiento solo contra endpoint permitido, no Issuer URL como SSRF libre. DevOps conserva IDs externos y alias unico de tarea, sin recalcular RN-03.

### Inventario relacional futuro

Son47 tablas nuevas proyectadas, no migradas; sin fusionar entes distintos en system_settings. Convenciones: id UUID PK; M=created_at/updated_at UTC y version>=1 con trigger incremento exacto; A=append-only sin UPDATE/DELETE/TRUNCATE. FK RESTRICT salvo referencia opcional explicita; toda relacion tiene indice FK, todo listado `(scope/owner,created_at,id)`/cursor. CHECKs no sustituyen validacion semantica de servicio. Los CHECK por tipo que acceden a otra tabla se implementan con trigger/locks o FK compuesta, nunca CHECK con subconsulta invalida. Definiciones y filas nuevas se crean solo en fase autorizada, sin sembrar valores. Fases F7..F12 son dependencias de implementacion, no permisos ya otorgados.

| Tabla proyectada | Claves, campos, indices y protecciones adicionales | Primera fase |
| --- | --- | --- |
| deployment_instances | Singleton confirmado por instalador, instance_uuid UNIQUE, setup_state, public_origin, config_revision FK, seal_epoch, manifest_revision; M; trigger de transicion setup irrepetible y origen HTTPS | F7 |
| configuration_revisions | revision BIGINT PK creciente, schema_version, changed_keys, sanitized_diff, actor_id FK users nullable solo setup externo, request_id, created_at; A; sin copiar secretos ni credenciales SQL | F7 |
| organization_profiles | Singleton FK deployment_instances, logo_asset_id FK private_assets, welcome/footer texto, palette tipada; M; no duplicar cuatro claves system_settings, validar contraste en servicio | F8 |
| security_policies | Singleton FK instancia, password/session/lockout/pagination/import limites tipados, revision FK; M; CHECK rangos RN-09/techos y auditoria atomica | F7 base/F8 extension |
| feature_flags | code UNIQUE de registry, enabled, config_revision FK; M; trigger/servicio impide habilitar codigo ausente y desactivar con invariantes pendientes | F8 |
| secret_key_versions | UUID PK, purpose, key_epoch UNIQUE por instancia/proposito, wrapped_dek, wrapping_nonce/tag, root_key_ref, algorithm fijo; A; UNIQUE(root_key_ref,wrapping_nonce); sin key en claro | F7 |
| encrypted_secrets | purpose, owner/config identificable, secret_version, key_version_id FK, ciphertext/nonce/tag, rotated_at; A; UNIQUE(owner,purpose,secret_version), UNIQUE(key_version_id,nonce); proposito/owner validados | F7 |
| private_assets | kind CA/cert/logo, media_type, size/hash, bytes BYTEA acotado privado, secret_ref FK solo claves cifradas separadas, scan_at si logo; A; CA parseada sin private key, logo<=1MiB sin contenido activo | F7 certificados/F8 branding |
| integration_configs | type/provider/scope_kind/department_id FK, name, config_schema_version, validated_config JSONB no secreto, secret_refs tipadas, state, tested_revision; M; CHECK ambito, UNIQUE tipo/nombre/ambito con NULLS NOT DISTINCT | F7 local/ClamAV F5; F8 centro |
| integration_health_checks | config_id FK/config_version, kind, status/latency/checked_at/result_code, job_id FK job_runs; resultado A, sin cuerpo/secreto; indice(config_id,checked_at,id) y validez ligada a version | F7 local/ClamAV F5; F8 centro |
| service_principals | name, approved_scopes, department_ids normalizados/validados, is_active, token_version, created_by FK users; M; sin password/rol humano; indice estado/owner | F9 worker/F11 API |
| api_keys | principal_id FK, public_prefix UNIQUE, token_hash UNIQUE/pepper_ref, scopes subconjunto, CIDR list tipada, expires_at/revoked_at; M para revocar, hash/scopes de token emitido inmutables, rotar crea fila nueva | F11 |
| webhook_subscriptions | config_id FK, event_codes permitidos, scope, signing_secret_id FK, retry_policy tipada, is_active; M; version invalida prueba y firma usa version capturada | F11 |
| webhook_deliveries | subscription_id FK, outbox_id FK, event_id, attempt_no, payload_hash, timestamp/status/http_code/next_attempt_at; UNIQUE(subscription_id,event_id,attempt_no); intento mutable solo hasta terminal, sin cuerpo sensible en visor | F11 |
| webhook_inbox | config_id FK, provider_delivery_id, body_hash, received_at/verified_at, job_id FK; UNIQUE(config_id,provider_delivery_id), A; mismo ID/cuerpo distinto se deniega, payload permitido cifrado/limitado | F11 |
| external_identities | config_id FK, issuer/subject UNIQUE conjunto, user_id FK, last_validated_at, is_active; M; nunca vinculo automatico por email ni auto-admin, revocar sesiones al desvincular | F11 |
| task_external_links | task_id/config_id FK, provider/repository/external_id/type, URL derivada permitida, alias capturado; UNIQUE(config_id,repository,external_id,task_id); M solo active/version, identidad inmutable y desvinculacion auditada sin DELETE | F11 |
| transactional_outbox | event_id UUID UNIQUE, event_type/schema_version/resource FK segun tipo, scope/actor, payload minimo validado, created_at; A para hecho, distribucion via deliveries/jobs; indice(created_at,id) | F9 |
| job_runs | kind/owner/request_id/idempotency_key, input_hash, state, attempt/retry_of_id FK propia, lease_token/lease_until, config_revision FK; UNIQUE(kind,owner,idempotency_key); M solo no terminal, indice(state,next_run_at,id) | F7 instalacion/F8+ trabajos |
| notification_rules | name/scope/department FK, trigger, conditions/actions JSONB permitidas, channel_config_ids validados, enabled; M; indice(scope,enabled,event_type), no expresion ejecutable | F10 |
| notifications | user_id FK, outbox_id FK, rule_version, safe_projection, created_at/read_at, version; UNIQUE(user_id,outbox_id,rule_version); solo read_at/version mutable, no contenido publico ni conteo por otro usuario | F10 |
| notification_deliveries | notification_id/config_id FK, channel, attempt_no, state/provider_ref/error_code; UNIQUE(notification_id,channel,config_id,attempt_no); terminal protegido y dedup logico por destinatario/evento/regla/canal | F10 |
| notification_preferences | user_id PK/FK, channels permitidos, quiet_start/end TIME, timezone IANA, opt_in; M; no facultad de habilitar canal/modulo desactivado | F10 |
| calendar_configs | name/scope_kind/department_id FK nullable para org, weekday_mask entero1..127, inheritance, revision; M; UNIQUE ambito con NULLS NOT DISTINCT, una configuracion efectiva por scope | F9 |
| calendar_holidays | calendar_id FK, holiday_date DATE, name; M/desactivacion, UNIQUE(calendar_id,holiday_date), indice fecha; sin feriados precargados | F9 |
| calendar_feeds | owner_user_id FK, scope derivado, token_hash UNIQUE, signing_key_ref, expires_at/revoked_at, version; M revocacion, indice(owner_user_id,expires_at), no access JWT persistido | F10 |
| calendar_sync_items | config_id/feed_id/task_id FK, event_kind start/current/original, external_uid/etag, source_version, last_sync_at; UNIQUE(config_id,task_id,event_kind), CAS de etag; sin escritura de fechas origen | F11 |
| task_dependencies | predecessor_task_id/successor_task_id FK tasks, created_by FK, active, M; CHECK distintos, UNIQUE par, indice inverso; trigger toma lock de grafo por plan y rechaza ciclo/ambito incompatible | F9 |
| task_impediments | task_id/owner_user_id FK, reason/opened_at/closed_at/resolution, M; CHECK cierre>=apertura y resolucion requerida; indice(task_id,closed_at), aperturas/cierres auditados sin borrar intervalos | F9 |
| templates | type/scope/department FK, name/current_version/is_active, M; UNIQUE nombre normalizado/ambito/tipo; permisos por tipo, catalogo inicialmente vacio | F9 |
| template_versions | template_id FK, template_version, payload JSONB validado/referencias catalogo, schema_version/hash, created_by FK; UNIQUE(template_id,template_version), A | F9 |
| recurrence_schedules | template_version_id/owner_user_id/calendar_id FK, frequency/interval/end_policy/missed_policy, next_due_at, enabled, M; CHECK limites/fin o cantidad, indice(enabled,next_due_at) | F9 |
| recurrence_occurrences | schedule_id/job_id FK, scheduled_for civil+zona capturada, occurrence_key UNIQUE(schedule_id,scheduled_for), generated_entity FK tipada, result; A al terminal, idempotencia entre reinicios/DST | F9 |
| custom_field_definitions | entity_type/key/scope/department FK, data_type, label, constraints/required_stage_ids permitidos, active, M; UNIQUE tipo/key/ambito; tipo/key inmutables tras uso | F9 |
| custom_field_options | definition_id FK, code/label/position/is_active, M; UNIQUE(definition_id,code), indice(definition_id,position,id), desactivar conserva valores | F9 |
| custom_field_values | definition_id FK y exactamente uno plan_id/objective_id/task_id FK; columnas text/NUMERIC(18,4)/DATE/boolean/option tipadas, M; UNIQUE definicion/entidad con NULLS NOT DISTINCT; trigger tipo/ambito/opciones | F9 |
| tags | name_normalized/scope/department FK, label/color_code permitidos/is_active, M; UNIQUE nombre/ambito; colores accesibles, no CSS/HTML | F9 |
| entity_tags | tag_id FK y exactamente un plan_id/objective_id/task_id FK, assigned_by FK/created_at; UNIQUE tag/entidad, M solo active/version; retiro logico auditado, sin borrar vinculacion historica | F9 |
| comments | exactamente un task_id/objective_id FK, author_id FK users, parent_comment_id FK propia nullable/inmutable, current_revision, annulled_at, M; indices recurso/created_at/id y padre/id; trigger mismo recurso/profundidad<=5/sin ciclo; texto solo en revisiones | F9 |
| comment_revisions | comment_id/author_id FK, revision_no/body/reason/created_at, annulment flag; UNIQUE(comment_id,revision_no), A; transicion atomica current_revision y tombstone | F9 |
| comment_mentions | comment_revision_id/mentioned_user_id FK, notification_event_id FK outbox cuando aplique; UNIQUE(revision,user), A; permisos revalidados, no autocomplete global | F9 |
| saved_views | owner_id FK, scope/department, entity_type/name/filter_schema_version/filters JSONB, M; UNIQUE owner/nombre/entidad/ambito; no SQL ni permisos capturados permanentes | F9 |
| import_jobs | job_id PK/FK job_runs, actor_id FK, entity_type/file_hash/mapping/preview_hash, config_revision, expires_at, state/version; CHECK estado de preview antes commit, hash/idempotencia ligados | F12 |
| import_rows | import_id FK, row_number1..1000, normalized_data cifrada/ref, errors tipados/row_hash; UNIQUE(import_id,row_number), indice(import_id,row_number); staging sin FK falsa a entidad no creada | F12 |
| export_jobs | job_id PK/FK, requester_id/final_evaluation_id FK opcional, format/filters/cut/scope/row_count/byte_count/hash/expires_at, result_storage_config_id FK y result_object_key privado; terminal inmutable, descarga reautoriza cada vez | F12 |
| retention_policies | category UNIQUE, minimum_days/legal_hold/responsible_user_id FK/approval_ref, M; CHECK dias aprobados, no DELETE por reducir numero; categorias historicas protegidas | F7 politica/F12 consola |
| backup_records | job_id FK, source_revision/instance_id, manifest_hash/dump_hash/size, encrypted_key_ref, private_location_ref, restore_job_id FK/result/duration; A; indice(instancia,created_at,id), sin descarga via SPA | F7 |

No se infiere que la futura BD final tenga ese numero de tablas: el inventario es propuesta47 nuevas mas19 dominio base, sujeto a revision/migraciones por fase, no head publicada ni66 tablas ya existentes. No hay DDL ejecutable en este documento. Relacion comun de configuracion/boveda/jobs y ejemplo de extension:

```mermaid
erDiagram
  integration_configs ||--o{ integration_health_checks : prueba
  integration_configs ||--o{ encrypted_secrets : referencia
  secret_key_versions ||--o{ encrypted_secrets : cifra
  integration_configs ||--o{ webhook_subscriptions : configura
  webhook_subscriptions ||--o{ webhook_deliveries : intenta
  transactional_outbox ||--o{ webhook_deliveries : origina
  users ||--o{ notifications : recibe
  transactional_outbox ||--o{ notifications : origina
  tasks ||--o{ task_impediments : registra
  tasks ||--o{ task_dependencies : precede
  comments ||--o{ comment_revisions : conserva
  custom_field_definitions ||--o{ custom_field_values : tipa
  templates ||--o{ template_versions : versiona
  template_versions ||--o{ recurrence_schedules : genera
  recurrence_schedules ||--o{ recurrence_occurrences : deduplica
  job_runs ||--o{ backup_records : evidencia
```

### Cambios aditivos sobre tablas existentes

- system_settings conserva cuatro claves/tipos actuales; ampliaciones del registry requieren revision versionada/contrato, no claves arbitrarias ni otro organization_timezone. Cada nueva tabla de politica tiene una sola fuente de verdad; un secreto nunca es value de setting.
- evidence_files conserva IDs/hash/storage_key/atestacion/versiones publicadas. Una futura columna nullable storage_config_id y provider_version admite legacy sin reescribir filas append-only: mapa tecnico aditivo de ubicaciones aprobado o revision de contrato especifica, nunca backfill de historia/firma antimalware inventada. Resolver ruta legacy requiere valor existente confirmado por operador; no default de proveedor. private_assets no sustituye evidencia ni usa su contenido para logos.
- tasks puede incorporar display_code unico autogenerado solo al crear, con prefijo confirmado, secuencia atomica y UUID permanente; legacy obtiene alias por backfill explicitamente autorizado sin tocar originales/historia. Sin prefijo aprobado, DevOps no vincula codigos ficticios. Campos/custom tags se almacenan aparte; no crear columna por definicion del cliente.
- task_history/audit_events solo amplian catalogo de eventos y columnas de identidad tecnica en revision nueva, conservan triggers append-only y todo hecho previo. Mutacion de extension que afecta tarea agrega hecho y version de tarea en misma transaccion. evaluations/evaluation_items finales no se alteran: extensiones leen foto v1 como v1 y nuevos reportes no la enriquecen retroactivamente.
- Para multi_select, custom_field_values conserva lista acotada de option_ids JSONB y trigger verifica pertenencia/actividad bajo lock de definicion/opciones; valores scalars usan columnas tipadas. No FK polimorfica opaca: entidades referenciadas tienen FK explicita y CHECK exactamente una, coherente con entity_type y departamento. Indices B-tree `(definition_id,number/date/option,entity_id)` segun rama y GIN acotado en listas/text search, creados por migracion de release tras EXPLAIN con volumen autorizado, nunca CREATE INDEX desde formulario.

### Privilegios, triggers y concurrencia

| Identidad futura | Permisos estrictos | Prohibiciones |
| --- | --- | --- |
| ocote_runtime | SELECT proyecciones/autorizacion; INSERT/UPDATE versionado en configuracion y entidades mutables; INSERT en A; SELECT ciphertext solo via repositorio de proposito necesario, nunca API publica | Sin DDL/CREATE/extension/TRUNCATE/DELETE historico, sin credencial migrador, sin UPDATE/DELETE de hechos A o ciphertext existente |
| ocote_migrador | DDL de revisiones aprobadas bajo maintenance/lock; grants explicitos y backfills versionados ensayados | No runtime ni sesion de negocio; no CREATE general heredado de F6 ni editar0001..0005 |
| Worker, rol tecnico futuro por aprobar | SELECT de configuracion/secretos de sus propositos, claim/update de jobs/deliveries no terminales, INSERT de resultados/outbox autorizado; comandos de recurrencia mismos services/politicas | Sin privilegio humano global ni DDL, no acceso universal a secretos de otro tipo/backup; particionar grants/vistas si comparte BD, no presumir RLS implementada |
| Agente operaciones, identidad SO/SQL separada por aprobar | Capacidades install/backup/restore-isolated/update sobre instancia/destinos aprobados; obtiene migrador solo durante release | No endpoint shell/SQL libre, no exponer dump/claves al admin web, no restore sobre origen por clic |

REVOKE PUBLIC en tablas/secuencias/funciones; grants por tabla/columna y version de paquete, no GRANT ALL. Permisos de ejemplo son requisitos, no roles creados. Pruebas SQL con cada identidad demuestran que un fallo en API no permite borrar hechos. Cambios de secreto/flag/configuracion requieren autorizacion y audit aun siendo admin; reautenticar sensible y no mostrar credencial por tener rol.

Triggers comunes: version+1 y columnas identidad inmutables; transiciones validas/terminales congelados; FK/ambito/tipo y append-only con rechazo de TRUNCATE; ciclos de dependencia bajo lock serializador compartido por todos los escritores del grafo. Pertenencia/alcance se valida tambien antes de consulta en services; no afirmar que trigger equivale a RBAC. Sin SECURITY DEFINER generico; cualquier funcion privilegiada futura fija search_path, valida capacidad y recibe grant minimo revisado.

Orden futuro de locks conserva prefijo F3: configuracion compartida/exclusiva -> departamento -> usuarios UUID ordenados -> lock de grafo/plan -> objetivo -> tareas UUID -> subtareas -> solicitud -> extension/definicion UUID -> job/outbox. Publicar regla requerida o cambiar catalogo toma configuracion exclusiva; operacion toma compartida antes de resolver requisitos. Claim de cola se confirma antes de acceder al dominio, sin red/leases largos bloqueando filas de tareas. Completar/crear dependencia/activar requisito/commit de import revalida versiones bajo mismos locks; deadlock/serialization/timeout normalizado409, rollback completo, cliente conserva formulario sin retry ciego.

### Puertas tecnicas por extension

F7 homologa soporte/dependencias D07, custodios D06, setup emparejado, TLS remoto verify-full, backup/restore con claves y origen preservado. F8 prueba AEAD/proveedor/escaneo y revocacion/recarga multi-proceso antes de activar configuracion; F9 prueba DAG inverso concurrente, campos requeridos/plantillas/festivos sin cambio de RN-03/RN-06; F10 prueba outbox/quiet hours/alcance al entregar; F11 replay/SSRF/firmas/JIT/revocacion y acceso de emergencia; F12 atomicidad de import, export final/limites, caida del agente y contingencia. Indices y politicas se miden con datos autorizados aislados; no numeros de capacidad, soporte de proveedor ni AA certificados por estos diagramas.
