# OCOTE: estado actual y roadmap

## 59. Detalle Enriquecido De Subtareas0017 (2026-12-21)

El esquema hasta0016 carecia de descripcion en subtasks. Nueva head unica0017 (sin
aplicar): TEXT NOT NULL DEFAULT '', limite10000 y downgrade bloqueado. No se modifican
0001-0016, roles SQL, datos/historia existentes, dependencias, instalacion o rc32.
Sin PG1 real, commit ni empaquetado. El ensayo opt-in comprueba preservacion y restore
del esquema final; conserva el presupuesto de conexiones de la correccion anterior.

Las subtareas admiten los mismos pasos enriquecidos que `tasks.description` sin HTML
ejecutable. Alta/edicion con permisos y versiones previos; omitir en PATCH conserva
el detalle, '' explicito lo vacia. Lecturas incluyen descripcion y metadatos. Historial
y auditoria son transaccionales. Tarea a todo ancho antes de la tabla y ojo por fila
para todos sus lectores. Editar desde el modal reutiliza el editor y conserva el borrador
ante409. Manuales y [SDD](01-spec-driven-development.md#detalle-enriquecido-de-subtareas0017-2026-12-21)
actualizados. [Comando PG1](05-paquetizacion-instalacion-y-actualizaciones.md#27-ensayo-de-subtareas0017-2026-12-21).

Gates focales: 25 casos PG0 de subtarea; 73 de entrega/fundacion, 6 PG1 omitidos.
Angular completo 339/339 y Architect production success=true, 453.44 kB iniciales/60
archivos. Los ocho casos de UI nuevos pasan, incluidas medidas de ancho 360/1280 CSS.
La tanda F4 aislada encontro un fallo preexistente de render de Timeline; la suite
completa posterior paso sin modificar ese test. Ruff completo y pip check aprobados.

PG0 sobre 16 suites, con LOCALAPPDATA temporal: 839 casos distintos aprobados y 47
omitidos. Primera tanda: 424/33; segunda: 413/14 y dos fallos por ISCC no encontrado
en el perfil temporal. Los dos casos Inno aprobaron al repetirlos con OCOTE_ISCC
explicito y el mismo aislamiento, sin modificar pruebas ni instalar dependencias.
No se cuenta la ejecucion inicial interrumpida. Las advertencias corresponden a
Starlette/httpx y al manifest duplicado intencional de la prueba negativa. Los 27
archivos protegidos, incluidas las revisiones0001-0016, conservan sus hashes de HEAD.

## 58. Evidencia Obligatoria Por Tarea0016 (2026-12-21)

El titular autoriza tasks.requires_evidence, nueva0016 posterior a0015, backend/API,
Angular, PG0 y ensayo PG1 opt-in preparado, sin SQL real/PG1/LOCALAPPDATA/commit.
Arbol inicialmente limpio.0001-0015/scripts/logos/locks y privilegios protegidos;
no cambios a la instalacion ni al payload rc31 existente. Fases previas permanecen
cerradas y actas anteriores intactas; no se renumeran contratos de dominio.

0016 agrega BOOLEAN NOT NULL DEFAULT false, unica head/downgrade bloqueado. No UPDATE
de tareas, historia, fechas, versiones o parametros. Modelo/API expone el flag en
crear/editar y estado compartido de detalle/listados/Kanban. Admin/lider en su alcance
pueden cambiarlo; colaborador/gerente rechazados, tareas terminales/409 protegidos.
Omitir el campo en edicion conserva su valor. Historial/auditoria antes/despues en
la transaccion existente y version optimista, sin vocabularios SQL nuevos.

Exigencia efectiva: etapa requiere OR (tarea requiere AND kind="completed"). Tarea
formal puede avanzar por etapas intermedias sin archivos si la etapa no los exige.
El cierre exige seleccion de evidencia disponible/verificada de la propia tarea.
Reglas de subtareas/dependencias, integridad/anulacion y carga configurada intactas.
UI agrega casilla autorizada con ayuda, indicador detalle/Kanban y modal con la misma
regla, avisos/carga/seleccion/version tras upload, sin saltarse el requisito.

Entrega/instalacion/readiness/cadena16 y --schema-step0015-0016 actualizados.
PG1 preparado: tres UUID propias, tarea/historia sinteticas anteriores, source0015,
dump cifrado/restore autenticado, upgrade0016/no-op en dos destinos/preservacion false,
segundo dump cifrado0016/restore en tercera UUID/compare_release_snapshot/ACL/seguridad/
no-op. Captura getpass, limpieza finally; nunca ocoteAppDatabase. No ejecutado en
este turno, no afirmar homologacion PostgreSQL18.4 ni migracion aplicada por mocks.

Gates finales:44 focales backend aprobadas; PG0 afectado770 aprobadas/43 omitidas/
2 advertencias/175.72s. Ruff backend/desktop/packaging y pip check aprobados.
Angular completo331/331/13.241s; Architect production success=true/453.44kB/60 archivos/
18.916s, presupuestos intactos. Los19 casos Angular nuevos pasan. La tanda focal
F4+task-evidence mantiene una asercion aislada de Timeline buscando .vis-timeline;
su test/logica no se modificaron y la suite completa posterior paso, sin ocultar
el resultado focal ni ampliar este incremento a corregir Timeline.
Advertencias PG0: Starlette/httpx y manifest duplicado intencional en negativo de firma.
26 protegidos incluidas0001-0015 coinciden con HEAD por hash. DDL PostgreSQL, unica
head16 y downgrade bloqueado verificados offline. Seis documentos/H1/nueve enlaces/
anclas/tabla del manual/historia previa y git diff --check aprobados.
SHA256 de la revision0016:
67cc7f679d77cb40f09347c9214bbf983cec76d873b1b8938dcf3308439aebc0.

Contratos: [SDD](01-spec-driven-development.md#evidencia-por-tarea0016-2026-12-21),
[arquitectura](02-arquitectura.md#tareas0016-y-exigencia-efectiva-2026-12-21) y
[entrega26](05-paquetizacion-instalacion-y-actualizaciones.md#26-evidencia-por-tarea-y-ensayo0016-2026-12-21).
Manual de formularios/README backend actualizados. Siguiente puerta: ensayo PG1
explicito antes de nuevo paquete firmado/actualizacion autorizada; no reiniciar
runtime0015 ni aplicar0016 al operador por este cierre tecnico local.

### PG1 Manual Bloqueado Por Conexiones Y Correccion Offline (2026-12-21)

El titular reporta que su ensayo0015->0016 falla en migrate_database con
psycopg.OperationalError/too many connections for role ocote_migrador; no resultado
PG1 completo acreditado. No se consulta PostgreSQL ni se aumenta CONNECTION LIMIT.
El engine temporal usa NullPool y conserva try/finally dispose. source/restored/
target se cierran en bloques with antes de migrar, no-op o pg_dump; comparaciones
conservan sus dos conexiones, sin sumar un engine/subproceso dentro de esos bloques.
Sin cambios a0001-0016, protegidos, privilegios, instalacion/LOCALAPPDATA o commit.

Tres casos PG0 con AST/dobles verifican scopes y NullPool/dispose en exito, error de
upgrade y error al conectar. Suites delivery_postgres/delivery_recovery:28 aprobadas/
5 omitidas/4.09s; Ruff de ambos tests y git diff --check aprobados. Comprobaciones
offline no sustituyen el reensayo real: el titular debe repetir el mismo selector
0015-0016 con captura privada nueva, sin reutilizar capturas del intento anterior.

## 57. Catalogo Ampliado De Evidencias0015 (2026-12-21)

Decision del titular tras lectura: la lista suma21 codigos, no20; confirma conservar
los21. Git prueba0014 ya versionada en de174a2/arbol inicialmente limpio; el titular
elige0015 y conservar0014 inmutable. No se edita0001-0014/scripts/logos/locks, no deps
nuevas/SQL/PG1 real/LOCALAPPDATA/commit ni alteracion de rc30/instalacion.

CATALOG/API/CHECK ampliados a21: ocho anteriores + WebP/GIF/TIFF, ODT/ODS/ODP,
MD/RTF/LOG/TSV/JSON/YAML/XML. Base pdf/png/jpeg, limite10 MiB y politicas existentes
intactos. Categorias en politica y S3/Azure; metadata/accept y MIME Windows canonico
dinamicos. Imagenes Pillow acotadas, ODF ZIP seguro/mimetype/body/manifiesto sin
macros/scripts (incluidos payloads renombrados), texto UTF-8 sin NUL, JSON valido,
XML sin XXE/DTD y RTF basico sin objetos activos. YAML no se interpreta. Descargas
local/remota attachment/nosniff explicitos, sin renderizar Markdown/XML/JSON en HTML.

0015 solo amplia CHECK, sin INSERT/UPDATE/DELETE/GRANT, downgrade bloqueado. Head15
y quince revisiones; ensayo PG1 UUID0014->0015 preparado con getpass, no ejecutado.
No afirmar ausencia de falsos positivos PostgreSQL de los nuevos CHECK por mocks;
ensayo real obligatorio antes de paquete/actualizacion autorizados.

Focales174 backend y14 Angular aprobadas. Gates finales: Ruff backend/desktop/packaging
y pip check aprobados; PG0 afectado584 aprobadas/10 omitidas/2 advertencias/210.57s.
Angular completo312/312/14.376s; Architect production success=true/453.44kB/60 archivos/
22.050s, sin rebajar presupuestos. Las advertencias PG0 son de Starlette/httpx y del
manifest duplicado intencional en prueba negativa de firma; no nuevos avisos de Ruff.
25 protegidos incluidas0001-0014 coinciden con HEAD por hash de contenido; unica head
0015/quince revisiones/un paso0014->0015/no-op0015 verificados sin ejecutar upgrade.
Cuatro documentos/H1/seis enlaces-anclas/secciones historicas y git diff --check
aprobados. Actas previas y referencia de catalogo8 en0014 son historicas, no se
reescriben para aparentar entrega21 anterior. Sin PG1 real ni migracion aplicada,
nuevo paquete, cambios de instalacion/LOCALAPPDATA o commit por esta pasada.

Contratos: [SDD](01-spec-driven-development.md#catalogo-ampliado-de-evidencias0015-2026-12-21),
[arquitectura](02-arquitectura.md#catalogo0015-y-validacion-de-documentos-2026-12-21)
y [entrega25](05-paquetizacion-instalacion-y-actualizaciones.md#25-catalogo21-y-puerta-de-entrega0015-2026-12-21).

## 56. Politica Curada De Evidencias0014 (2026-12-21)

El titular autoriza0014/Fase2 tras parada de analisis: system_settings.key y
evidence_files.media_type cerrados, allowed_mime externo limitado a tres. Implementacion
sin SQL/PG1 real/LOCALAPPDATA/commit ni alterar0001-0013/scripts/logos/locks/privilegios.
No se cambia evidencia historica ni configuracion existente. Nueva base pdf/png/jpeg
solo si falta evidence_allowed_types; evidence_max_bytes conserva valor previo.

Catalogo ocho formatos; OOXML con ZIP limitado/firma/partes/XML/relaciones y sin macros,
traversal, symlinks ni ActiveX; TXT/CSV UTF-8 sin NUL. Firmas base y proveedor activo
intactos. Politica administrativa con contraseña actual/motivo/ambas versiones y
auditoria; tipos/limite efectivos compartidos entre upload, metadata, detalle y transicion.
S3/Azure usan catalogo ampliado; vacio cierra cargas. Limite global unico<=10 MiB.

HEAD0014 y verificador de catorce revisiones; soporte de preservacion permite solo
la fila base nueva autorizada, sin relajar datos/catalogo/ACL/guardas. Tests historicos
siguen fijando0012/0013 cuando procede y salud exige0014. Ensayo real UUID0013->0014
en test_delivery_postgres.py: dump cifrado/descifrado autenticado/restore/migracion/no-op
en ambos destinos/catalogos vivos/seguridad y preservacion de evidence_max_bytes=4096.
No ejecutado; tres PG1 omitidas en PG0. CLI captura secretos con getpass, nunca argumentos.

Focales:61 backend evidencias/administracion y13 Angular politica/tareas aprobadas;
incluyen rechazo de relaciones de macros con binarios renombrados.
Gates finales: Ruff backend/desktop/packaging y pip check aprobados; PG0 afectado470
aprobadas/9 omitidas/2 advertencias/267.87s. Angular completo311/311/15.099s;
Architect production success=true/453.44kB/60 archivos/24.916s, sin rebajar presupuestos.
24 protegidos incluidas0001-0013 coinciden con HEAD por hash de contenido; unica head
0014/catorce revisiones/un paso0013->0014/no-op0014 verificados sin ejecutar upgrade.
Cuatro documentos/H1/anclas/contratos anteriores y git diff --check aprobados.
PG0 no homologa nuevos CHECK, motores,
proveedores reales ni permite aplicar0014 a la instalacion del operador.

Contrato en [SDD](01-spec-driven-development.md#politica-curada-de-evidencias0014-2026-12-21),
[arquitectura](02-arquitectura.md#evidencias0014-catalogo-y-limites-efectivos-2026-12-21)
y [entrega24](05-paquetizacion-instalacion-y-actualizaciones.md#24-politica-de-evidencias0014-y-puerta-pg1-2026-12-21).
No nuevo ZIP/EXE/instalacion por esta pasada. Siguiente puerta: PG1 real aprobada
antes de empaquetar salto0014; mantener firma/backup/restore/fencing y no reutilizar
el recuperador historico rc28 como actualizador generico a0014.

## 55. Rafagas Estaticas En Arranque Desktop (2026-12-21)

El titular autoriza correccion del limite HTTP y regresion PG0; no modificar
instalacion bajo LOCALAPPDATA/protegidos ni commit. Perfil Desktop fijaba
http_concurrency=8 en Settings.channel_defaults y el host usaba fallback8; Uvicorn
rechazaba rafagas frias de chunks con503 antes de login. Ambos valores pasan a64,
manteniendo techo acotado, pool SQL2/overflow0 y timeouts. Web conserva su default64;
backlog no se configura explicitamente, conserva el valor de Uvicorn.

Regresion test_desktop_cold_start_serves_24_concurrent_static_requests_without_503:
Uvicorn real en loopback/puerto efimero,24 conexiones HTTP sin keep-alive/caché y
barrera que acredita24 solicitudes simultaneas; CSS/JS responden200 y contenido
esperado, cierre cooperativo verificado. No SQL ni lectura de instalacion real;
no equivale a ensayo navegable completo ni carga productiva TLS.

Gates: Ruff backend/desktop/packaging limpio, PG0 Desktop/delivery307 aprobadas/2
omitidas/2 advertencias/160.36s y git diff --check aprobado. Protegidos, estado del
operador y archivos instalados rc28 sin cambios; no nuevo paquete ni commit.

## 54. Comparador0013 Y Recuperacion Verificada rc28 (2026-12-21)

El titular autoriza correccion, regresiones offline y comandos futuros; no ejecucion
PG1 ni recuperacion sobre su instalacion en esta pasada.0001-0013/scripts/logos/locks
intactos, sin ampliar privilegios de runtime/migrador ni commit. Acta53 y anteriores
conservan sus resultados; aprobar PG0 no homologa el salto SQL ni cierra el intento.

Defecto demostrado en memoria: compare_release_snapshot aplicaba equivalencia estricta
de uq_active_file_validator/uq_file_validator_kind solo a0012;0013 heredaba esos indices
pero omitia la normalizacion. Casts equivalentes aceptados con0012 fallaban con0013
como RESTORED_SNAPSHOT_DIFFERS, ocultado por el host como DESKTOP_UPDATE_FAILED.
rc28 coincidia con el checkout/manifiesto y el backup cifrado con su hash. No se
recupero el catalogo literal del restore ya eliminado: atribucion historica exacta
pendiente del nuevo ensayo real; clúster detenido/no iniciado en el diagnostico.

La regla ahora sigue ascendencia Alembic desde0012 y mantiene presencia, forma,
propiedades y tabla de verdad; ninguna diferencia arbitraria se ignora. Fallos pasan
a DELIVERY_* con subetapa/secciones/indices y hashes, sin datos/SQL/secretos; host y
failure.json filtran metadata. El recibo original del operador nunca se sobrescribe.

PG1 nuevo en test_delivery_postgres.py::test_real_0012_to_0013_encrypted_restore:
dos UUID, PG18.4, datos sinteticos validos, dump cifrado/descifrado autenticado/restore
real,0012->0013/no-op en ambos destinos y comparacion de catalogos vivos/seguridad.
Siempre intenta limpieza con identidad/owner/sesiones, sin FORCE ni ocoteAppDatabase.
Requiere captura getpass desde tools.delivery_recovery pg1; no usa DSN/secretos en CLI
o entorno. Obligatorio antes de empaquetar nuevos saltos de esquema; aqui omitido.

Recuperador tools.delivery_recovery recover externo al payload firmado: solo intento
d963a21d-2bce-4d1a-9b29-37c6008d7590/upgrade-aa8cee4fe36443c7a079c591d1491796/rc28.
Respalda evidencia/estado/config/marcadores con hashes bajo recovery-UUID; exige
artefacto/manifiesto/ancla/raiz originales. Inicia solo PG propio detenido, confirma
instancia/head/ledger en READ ONLY y restaura backup en UUID nueva. Compara datos
historicos/catalogo/triggers/ACL/politicas/boveda/raiz, descontando solo su propia fila
del ledger. Locks/sin escritores/no-op y CAS de version1 cierran el mismo intento;
recibo HMAC liga rc28/backup/instancia/request/mantenimiento. Resume reapertura TLS
existente/STOP y PG propio detenido antes del binding, limpia UUID. Fallo conserva o repone
mantenimiento/pendiente y escribe diagnostico en recovery-UUID, no borra evidencia.
CAS ya completado puede revalidarse sin otra transicion; un estado parcial posterior
de reapertura no compatible bloquea para nueva revision, nunca se resetea para fingir cierre.

Captura silenciosa: postgres/migrador con getpass; runtime desde bootstrap.dpapi o
getpass si falta. Credenciales solo memoria/entorno privado acotado de pg_dump/restore,
limpiadas al terminar. No instalar otro payload, repetir upgrade() ni editar0013.
Procedimiento/comandos en [entrega23](05-paquetizacion-instalacion-y-actualizaciones.md#23-comparador0013-y-recuperacion-verificada-2026-12-21).
Gates offline finales: Ruff backend/desktop/packaging limpio, pip check sin requisitos
rotos; suites afectadas360 aprobadas/4 omitidas/2 advertencias/158.14s.17 pruebas del
recuperador/comparador pasan con dobles; PG1 nueva omitida, no ejecutada.24 protegidos
incluidas trece migraciones/scripts/logos/locks coinciden con HEAD por hash de contenido.
Documentos H1/enlaces/anclas/contratos historicos y git diff --check aprobados;
ambos subcomandos --help verificados sin operacion. PG1 y recuperacion no ejecutadas.
Nueva comparacion READ ONLY se ejecuta fuera de la transaccion de escritura CAS;
locks se mantienen hasta finalizar validacion, evitando subtransacciones incompatibles.

## 53. Anulacion Canonica0013 Y Subtareas Propias (2026-12-21)

El titular autoriza migracion aditiva0013, baja logica del nucleo, departamento de
objetivo sin tareas, creacion/anulacion de subtareas propias por colaborador y accesos
directos Angular. Sustituye la parada de acta52; actas previas se conservan. Solo
implementacion y gates offline: no SQL, PG1, ocoteAppDatabase, EXE productivo, servicios ni commit.
Revision nueva20261221_0013/down_revision20261130_0012;0001-0012, scripts, logos y
locks protegidos intactos; ningun DELETE concedido a ocote_runtime.

Contrato en [SDD](01-spec-driven-development.md#anulacion-canonica0013-y-subtareas-del-colaborador-2026-12-21)
y [arquitectura](02-arquitectura.md#nucleo0013-estado-de-anulacion-y-proyecciones-activas-2026-12-21).
Tres campos canonicos de baja con CHECK, indices, actor/motivo10..2000 y auditoria
diferida; originales, terminales, historia y finales inmutables. Departamento cambia
solo sin tareas incluso historicas; impedimentos solo resolubles. Subtareas propias
pueden crearse/completarse/anularse por colaborador, nunca editar/anular tarea padre.

Cambios principales: modelos/servicios/schemas y routers de operaciones; conteos de
Analitica y Timeline; retirada atomica de item de tarea anulada de borradores; listas,
Detalle y selectores activos sin anuladas/ancestros. RN-03 y pending_closure excluyen
anuladas. Backend audita e incrementa version de recurso/padre/draft segun corresponda.
Angular incluye botones en filas/Detalle, departamento con bloqueo explicativo,
confirmaciones con motivo/409 y desactivaciones directas de Plantillas/Etiquetas/Campos/
Festivos/Recurrencia; historial y campos de anulacion en espanol.

Verificador de paquete/head actualizado a trece revisiones; tests historicos0012
anclados a revision exacta. Primer PG0 completo detecto supuestos de head0012 y se
corrigieron; compatibilidad simulada0011/0012/0013->0013 y no-op aprobada. No se
modifican artefactos ni helpers historicos, ni se ejecuta empaquetado productivo.
Dos fixtures Desktop de paquete/recibo vigente se alinearon a HEAD; no se relajan
firma, HMAC, TLS ni mantenimiento. Primera repeticion focal encontro fallo transitorio
de cierre cooperativo en el negativo de cache; siguiente focal4/4 y PG0 completo pasan.
La suite existente compila una fixture Inno sintetica en temporales, sin instalacion,
SQL, runtime distribuible ni entregable cliente; no equivale a nuevo piloto.

Pruebas focales:37 PG0 de anulacion/roles/409/motivo/departamento/RN-03/borradores y12
Angular de comandos/visibilidad/409/subtareas propias/departamento/secundarios/etiquetas.
PG1 en tests/test_cancellation_postgres.py preparado, tres casos omitidos con PG0;
requiere DSN privado explicito y base UUID nueva sin tablas. No ejecutado ni homologado.
No afirmar revision, salud ni permisos del origen por pruebas offline.

Gates finales offline aprobados: PG01119/114 omitidas/13 advertencias/164.93s;
Ruff backend limpio y pip check sin requisitos rotos. Tras ajuste de formato E501,
anulacion focal37/37 nuevamente aprobada. Angular307/307 ChromeHeadless/7.704s;
produccion Architect success=true/453.44kB iniciales/60 archivos/16.261s, sin desactivar
typecheck o presupuestos. Advertencias Python de dependencias y ZIP negativo;
Angular conserva avisos404 de configuration en fixtures, no fallos de la suite.
AST/cadena Alembic: unica head0013, trece revisiones, un paso0012->0013 y no-op0013;
sin ejecutar upgrade.23 archivos protegidos, incluidas doce migraciones previas,
coinciden por hash Git de contenido con HEAD; scripts/logos/locks intactos.
Documentos: H1 unico, enlaces/anclas locales y contratos historicos preservados;
git diff --check aprobado.0013 implementada offline, no aplicada ni homologada.

Validacion visual completa pendiente por decision expresa del titular tras tres
intentos del driver nuevo. Capturas parciales1280 de listado/edicion/anulacion de Plan,
sin desbordamiento/contraste rechazado en esos estados. No acredita360px ni AA completa.
Driver f13_visual.cjs conserva los helpers previos y usa API sintetica/perfil temporal/
preview8475; detenidos tras cada intento, sin cambiar confianza del SO ni operar datos.
No ejecutarlo nuevamente por esta autorizacion de cierre de gates.

Siguiente puerta: solo tras gates offline completos, nueva autorizacion PG1 en destino
aislado.0013 no aplicada; aprobacion local no sustituye triggers/RN-03 reales, restore,
homologacion cliente o revision visual completa. Sin renovacion de excepciones.

## 52. Auditoria De Edicion Y Eliminacion: Parada Antes De0013 (2026-12-21)

Auditoria previa solicitada por el titular sobre el checkout60c3798. Se revisan routers,
servicios, Angular y las doce revisiones0001-0012 como texto/AST; no se importa ni ejecuta
upgrade, no se conecta a PostgreSQL ni se comprueban permisos del servidor real.
El conjunto solicitado no puede completarse con el esquema actual: cambiar departamento
de objetivo y editar datos de apertura de impedimentos contradice triggers vigentes.
Se cumple la parada del Paso1: solo esta acta, sin codigo, nuevas pruebas o0013.
No PG1, SQL, cambios en ocoteAppDatabase, protegidos, dependencias o commits.
El commit60c3798 es baseline aportada por el titular, no una operacion de esta auditoria.

### Matriz Del Nucleo

Las rutas de API llevan prefijo /api/v1. "Sin migracion" significa capacidad del
esquema y comandos actuales, no accion nueva implementada o homologada hoy.

| Modulo | Backend y Angular actuales | Faltante o limite | Posible sin0013 |
| --- | --- | --- | --- |
| Planes /planes | PATCH /annual-plans/{id}: titulo; POST /period-changes: horizonte/fechas; POST /status-changes: activar/cerrar. Angular ofrece estos comandos en Detalle. | Faltan acciones de edicion en filas y baja en backend/UI. No existe descripcion del plan ni estado de anulacion. Cerrar no equivale a eliminar. | Accesos de edicion en listado y comandos actuales si; agregar descripcion, cancelled/deleted_at o DELETE controlado requiere0013. |
| Objetivos /objetivos | PATCH /objectives/{id}: titulo/descripcion; POST /period-changes: horizonte/fechas. Edicion en Detalle. | Faltan edicion en filas y baja en ambos. El departamento y plan padre no son editables ni siquiera sin tareas. | Edicion de campos actuales si; cambio de departamento requiere0013; baja canonica necesita un modelo autorizado. |
| Tareas /tareas y Detalle | PATCH /tasks/{id}: titulo/descripcion enriquecida/prioridad; assignments, schedule-changes, due-date-changes y stage-transitions. Botones en Detalle. | Listado enlaza a Detalle, sin edicion directa; baja ausente en ambos. No hay deleted_at/cancelled. No se modifica trabajo completado. | Edicion y accesos directos si; no DELETE con permisos/triggers actuales. Una baja persistida debe disenar su estado y efecto en lecturas/cohorte. |
| Subtareas en Detalle | PATCH /subtasks/{id}: titulo; completion, schedule-changes y due-date-changes. Angular los ofrece por botones/menu. | Baja ausente en ambos. status solo pending/completed; completadas no reabren ni cambian. RN-03 cuenta todas las subtareas. | Edicion/fechas/completar si; no DELETE actual. Una baja debe excluir anuladas consistentemente del denominador RN-03 y proteger historia. |

Fuentes: [router de operaciones](../backend/app/routers/operations.py),
[servicio y RN-03](../backend/app/services/operations.py),
[schemas](../backend/app/schemas/operations.py),
[Planificacion Angular](../src/app/operations/planning.page.ts),
[listado de tareas](../src/app/operations/tasks.page.ts) y
[Detalle de tareas/subtareas](../src/app/operations/task-detail.page.ts).

RBAC actual: planificacion admin/gerente; edicion, reasignacion e inicio de tarea y
subtarea admin/lider; compromiso vigente admin/gerente; transicion/completar
admin/lider/colaborador, siempre con alcance. Lider solicita cambios de compromiso,
no los aplica directamente. Subtarea usa expected_version y expected_task_version;
tarea/plan/objetivo usa expected_version. No ampliar roles para agregar un boton.

### Matriz De Otros Modulos

| Modulo | Edicion y baja actuales en backend/UI | Mejora posible sin0013 o bloqueo |
| --- | --- | --- |
| Plantillas | PUT /collaboration/templates/{id}; nueva version inmutable del contenido; checkbox is_active en editor. | Accion explicita Desactivar/Archivar y editar/quitar elementos mediante nueva version del payload; nunca borrar template_versions. |
| Etiquetas | PUT /collaboration/tags/{id}; editar y desactivar is_active en formulario. Valores asignados se retiran por metadata. | Boton explicito Archivar con motivo, conservar scope_kind/department_id y versiones. |
| Campos personalizados | PUT /collaboration/custom-fields/{id} con preflight; editor active. Opciones editan is_active. Valores se editan/vacian por metadata. | Botones explicitos Desactivar campo/Archivar opcion; conservar key, tipo, alcance, identidad de opcion y preflight. No borrar valores historicos. |
| Dependencias | PUT /tasks/{id}/dependencies con active=false; Angular Retirar dependencia. | Ya tiene baja logica con motivo/version de tarea, predecesora y plan. No editar extremos: retirarla y crear otra relacion, conservando DAG. |
| Impedimentos | POST /tasks/{id}/impediments y /impediments/{id}/resolution; Angular abrir/resolver. Sin editor de datos ni eliminacion. | Resolver si; editar responsable/motivo/severidad/tipo/area/apertura requiere0013 por protect_f9_record. Resolver no es una eliminacion y no se debe disfrazar como tal. |
| Comentarios | PUT /collaboration/{tipo}/{id}/comments/{comentario}; editor y Anular en Angular, annulled_at y revisiones. | Ya permite editar/anular autor o admin con versiones de recurso/comentario; conservar revisiones, padres y terminales. Anulados siguen visibles como tombstone, sin cuerpo activo. |
| Vistas guardadas | PUT /collaboration/saved-views/{id}; Angular Editar/Archivar, active=false. | Ya soportado para propietario/admin y alcance; no cambiar owner_id/entity_type/scope_kind/department_id. |
| Recurrencia | PUT /collaboration/recurrence-schedules/{id}; editor enabled. | Boton explicito Deshabilitar; reglas usadas solo permiten enabled/next_due_at/version/updated_at. Cambiar regla usada requiere otra programacion, no reescribir ocurrencias. |
| Departamentos/usuarios | PATCH /departments/{id} y /users/{id}; edicion y is_active en formulario administrativo. | Accion explicita Desactivar con motivo y guardas actuales; nunca eliminar identidades referenciadas o perder auditoria. |
| Prioridades/horizontes/etapas/transiciones | PATCH administrativos, editores is_active y grafo. | Desactivar entradas no protegidas; normal, custom, inicial/terminal y grafo valido conservan guardas409. No boton Eliminar indiscriminado. |
| Parametros/seguridad/modulos/custodia | Edicion administrativa tipada, version y, donde corresponde, reautenticacion. Modulos usan enabled. | Configurar/deshabilitar, no borrar configuracion obligatoria; zona bloqueada desde tareas/evaluaciones y roles/formulas no configurables. |
| Branding/logos | Configurar y reset con backend/UI; assets privados inmutables. | Reset de configuracion, no DELETE de logos/assets ni cambios en public/logos. |
| Calendarios/festivos | Editores backend/UI; festivos is_active; calendario no tiene active. | Archivar festivo si; no baja de calendario existente sin nuevo modelo/0013. Conservar reglas/calendarios usados por recurrencia. |
| Almacenamiento/validadores/conectores | Configurar/probar/activar y desactivar donde ya existe el comando, backend/UI. | Acciones actuales, sin borrar destinos/secretos/historia; mantener Guardar->Probar->Activar y validador unico, sin fallback. |
| Actores tecnicos | Editores administrativos is_active en colaboracion/integraciones/notificaciones. | Revocacion explicita conservando identidad, permisos tipados y version; no eliminar actores de auditoria. |
| API keys/SSO/feeds | Rotar/revocar claves, revocar vinculacion externa o feed, backend/UI. | Ya tiene revocacion; no editar el secreto existente ni borrar vinculaciones/eventos historicos. |
| Enlaces externos | Crear y desactivar /tasks/{id}/external-links/{enlace}/deactivate, backend/UI. | Baja logica existente con version y motivo; identidad externa no editable. |
| Suscripciones/reglas de notificacion | Editores backend/UI con enabled; conectores tambien desactivan. | Boton explicito Pausar/Deshabilitar mediante comandos actuales; conservar entregas, intentos y deduplicacion. |
| Notificaciones/preferencias | Marcar leida y editar preferencias, backend/UI. | No DELETE actual ni edicion libre del mensaje entregado; retirar mensaje requeriria nuevo contrato/estado, no confundirse con Marcar leida. |
| Solicitudes de fecha | Aprobar/rechazar/cancelar, backend/UI; pending -> terminal. | Cancelar pendiente ya existe con motivo/version; nunca modificar decision terminal. |
| Importaciones/reportes/respaldos | Mapping/dry-run/commit de importacion, generar/consultar reportes, backup/restore verificado. | No CRUD indiscriminado de jobs ni artefactos; no existe baja generica. Extender estados requiere contrato y, cuando afecte CHECK/trigger,0013. |
| Agente/retencion | Configurar/probar/activar/desactivar agente y editar politicas, backend/UI. | Desactivar agente ya existe; editar retencion no autoriza purga ni eliminar respaldos/evidencia/historia. |
| Evaluaciones | Recalcular draft/finalizar, backend/UI; no DELETE de evaluacion, ni siquiera draft. | Usar comandos actuales; evaluation_items DELETE solo durante recalculo draft. Finales e items sellados permanecen inmutables. |
| Auditoria/historia/releases/versiones/intentos | Solo lectura o append-only segun tabla. | Nunca agregar Editar/Eliminar a audit_events/task_history/release_history, template_versions, revisiones de comentarios o intentos inmutables. |

Fuentes operativas adicionales: [router colaboracion](../backend/app/routers/collaboration.py),
[servicio colaboracion](../backend/app/services/collaboration.py),
[UI colaboracion operativa](../src/app/operations/collaboration.ts),
[UI colaboracion administrativa](../src/app/admin/collaboration.page.ts),
[vistas](../src/app/operations/search.ts), [evidencias](../src/app/operations/evidence.ts).
Administracion: [router](../backend/app/routers/administration.py),
[servicio](../backend/app/services/administration.py), [UI](../src/app/admin/admin.page.ts).
Enterprise/integraciones/notificaciones/bulk se contrastan en sus routers y paginas
admin correspondientes; las capacidades indicadas no implican proveedores reales homologados.

### Restricciones SQL Exactas Para Autorizar0013

| Superficie | Restriccion actual | Decision requerida antes de0013 |
| --- | --- | --- |
| DELETE del nucleo, incluso borradores sin dependencias | 0003 concede SELECT,INSERT,UPDATE, nunca DELETE, a ocote_runtime. protect_f3_core rechaza todo TG_OP='DELETE' con SQLSTATE23514. | Preferir baja logica. Si se autoriza DELETE de borrador: GRANT minimo y trigger condicional, no retirar proteccion global. |
| Plan eliminado/cancelado | CHECK status IN ('draft','active','closed'), CHECK de activated_at/closed_at y trigger solo draft->active->closed; closed es inmutable. No descripcion/deleted_at. | Definir marcador de baja o cancelled y guardas; si cancelled, ampliar CHECK/transiciones de forma acotada. Descripcion nueva necesita columna. Nunca usar closed como anulacion. |
| Objetivo cambia departamento | protect_f3_core compara NEW.department_id y NEW.annual_plan_id con OLD y rechaza cualquier diferencia. | Autorizar excepcion exacta, solo recurso elegible/sin vinculados, validar permisos/contexto y no mover tareas o evaluaciones existentes. |
| Baja de objetivo/tarea/subtarea | No marcador canonico de anulacion en estas tablas. Subtask status IN ('pending','completed') y CHECK completed equivale a completed_at no nulo. | Definir estado persistido y lecturas activas, preservar originales y terminales; ampliar solo CHECK necesarios si se agrega estado. |
| Evento dedicado de anulacion de tarea/subtarea | 0008 reemplaza el CHECK anterior por ck_f9_history_type con vocabulario cerrado, sin task_deleted/task_cancelled/subtask_deleted/subtask_cancelled. | Ampliar vocabulario en revision nueva si se eligen esos eventos; audit_events tambien tiene CHECK cerrado si se agregan tipos. No reutilizar evidencia/comentario para fingir cancelacion. |
| DELETE con historia o evaluaciones | FK task_history.task_id y (subtask_id,task_id), due_date_requests, evidence_files, evaluation_items y otras relaciones usan ON DELETE RESTRICT. Cada alta de tarea/subtarea anexa historia. | No cascadas ni borrar historia para liberar FK. Baja logica conserva referencias. GRANT por si solo no resuelve estas FK. |
| Tareas/subtareas completadas | protect_f3_core rechaza UPDATE si OLD.completed_at IS NOT NULL y cualquier cambio de original_due_date o padre. | Mantener esta proteccion;0013 no autoriza reabrir o borrar cerradas. Servicio de baja debe bloquear tareas en evaluation_items de evaluacion final. |
| Impedimento editable | IMMUTABLE de0008 contiene task_id,owner_user_id,reason,severity,kind,required_area,opened_at; protect_f9_record lanza F9_IMMUTABLE_IDENTITY/23514. Tambien bloquea terminal closed_at. | Autorizar revision auditada de datos concretos de impedimento abierto; no editar apertura historica ni terminal resuelto. Baja distinta de resolucion necesita estado/contrato propio. |
| Calendario eliminable | calendar_configs no dispone de active ni marcador de baja; F8 impide DELETE/TRUNCATE y hay referencias de recurrencia. | Si se solicita baja, autorizar estado persistido y politica de referencias; no eliminar calendario usado ni reescribir fechas generadas. |
| Evaluacion final/registro de historia | protect_f6_evaluation impide DELETE incluso draft y UPDATE final; protect_f6_item protege snapshot final. Otros triggers append-only protegen historia. | Ninguna autorizacion0013 debe eliminar estas invariantes. No convertir evaluation_items DELETE de draft en permiso para borrar tarea/evaluacion. |

DDL rector: [0003 nucleo](../backend/alembic/versions/20261124_0003_operations.py),
[0004 evidencias](../backend/alembic/versions/20261124_0004_evidence.py),
[0005 evaluaciones](../backend/alembic/versions/20261125_0005_evaluations.py),
[0007 enterprise](../backend/alembic/versions/20261125_0007_enterprise.py),
[0008 colaboracion](../backend/alembic/versions/20261125_0008_collaboration.py) y
[0012 validador](../backend/alembic/versions/20261130_0012_file_validation.py).
0008 agrega template_version_id al nucleo, no una baja.0012 solo extiende validacion
de archivos; ninguna revision posterior a0003 sustituye protect_f3_core o habilita DELETE
del nucleo. RN-03 se calcula en servicios con COUNT de subtareas, no es una columna o
trigger de porcentaje: baja logica necesita filtrar anuladas en todos los calculos,
detalle/listas/Kanban/analitica y proteger snapshots finales, no solo ocultar la fila.

La ausencia de deleted_at no demuestra que PostgreSQL prohiba toda proyeccion JSON de
historia. Esa alternativa seria un modelo nuevo: no existe para el nucleo y no resuelve
el bloqueo independiente de departamento de objetivo ni datos de impedimento. No se
implementa usando audit_events como estado sustituto sin contrato y decision explicitos.

### Verificacion Y Siguiente Decision

Verificacion de esta pasada: inventario estatico de doce revisiones, contraste de rutas
incluidas las registradas dinamicamente, comandos de servicios, campos de formularios
y triggers/grants/CHECK/FK. Se valida Markdown/enlaces/anclas/preservacion de acta51,
AST y git diff --check. No se ejecutan suites PG0/Angular/build/Ruff/pip porque el Paso2
queda detenido antes de cambios de codigo; los resultados de acta51 son antecedentes,
no gates nuevos. Sin UI nueva no se acredita contraste AA ni capturas1280/360 de esta pasada.

Decision siguiente: autorizar por separado un corte sin migracion (edicion en filas y
botones explicitos de archivar/desactivar ya soportados), o definir y autorizar el
contrato0013 para bajas del nucleo y excepciones de edicion. No crear0013 ni avanzar
automaticamente en implementacion parcial por esta auditoria.

## 51. Evidencias Y Descripcion Enriquecida De Tareas (2026-12-21)

Incremento autorizado sobre feature/desktop-app. No se modifica ocoteAppDatabase ni
se ejecutan SQL, migraciones, instalacion, EXE o commits. Scripts, revisiones aplicadas,
logos y locks protegidos permanecen intactos; no se agregan dependencias externas.
Acta50 y sus resultados anteriores se conservan como antecedentes independientes.

- Kanban, Detalle y transicion consultan evidencias con limite5, permitido incluso con
  politica minima, y siguen next_cursor. Se retiran limites fijos25/50/100 de esta
  superficie. Completar sigue exigiendo evidencia valida segun el servidor.
- El dialogo de transicion permite cargar evidencia verificada y seleccionarla antes
  de completar; usa la version de tarea devuelta por la carga, no la version anterior.
  Tambien ofrece acceso directo a evidencias en Detalle. No se habilita cierre pendiente
  de evidencia ni se omiten scanner, almacenamiento privado, permisos o CSRF.
- Descripcion de tarea: editor nativo Angular, documento OCOTE_RICH_V1 con parrafos,
  encabezados, negrita, cursiva, listas y enlaces HTTPS sin credenciales. Conserva
  texto plano anterior; nunca interpreta HTML heredado. Pegado solo texto, render
  estructurado sin innerHTML y validacion servidor de claves, tipos y enlaces.
  Maximo10000 caracteres serializados,200 bloques y500 segmentos; sin ampliar esquema.
- Detalle muestra Cargar evidencia, Modificar y Eliminar para roles autorizados y tarea
  abierta. Modificar permite anotacion o reemplazo escaneado. Eliminar es anulacion
  logica con motivo: conserva archivo original, almacenamiento e historia inmutables.
  Evidencia anulada no aparece como activa ni puede descargarse o usarse para cerrar.
- POST /api/v1/evidence/{id}/metadata y /withdrawals reciben expected_version de tarea,
  motivo y, para metadata, descripcion de hasta2000 caracteres. POST
  /api/v1/evidence/{id}/replacement recibe archivo, expected_version y motivo en
  X-Evidence-Reason. Reemplazo publica nuevo archivo y anula el anterior atomicamente.
  Cambios anexan task_history y audit_events, incrementan version y conservan409;
  no agregan DELETE, columnas, vocabulario de eventos SQL ni revision aplicada.

Archivos de implementacion y regresion de esta pasada:

- Angular: operations/transition.ts, evidence.ts, evidence-upload.ts, execution.page.ts,
  tasks.page.ts, task-detail.page.ts; shared/editor.ts, rich-text.ts, rich-text-editor.ts;
  core/api.ts y task-evidence.spec.ts, todos bajo src/app/.
- Backend: app/core/rich_text.py y errors.py; app/schemas/operations.py;
  app/services/evidence.py; app/routers/execution.py; tests/test_evidence.py y
  tests/test_operations.py, todos bajo backend/.
- Contrato vigente en [SDD](01-spec-driven-development.md#descripcion-enriquecida-y-evidencias-de-tareas-2026-12-21).

Gates actuales: Angular ChromeHeadless295/295; PG01080 aprobadas/111 omitidas/13
advertencias en160.85s; Ruff backend y pip check aprobados. Produccion Architect
success=true,453.44kB iniciales y59 archivos. Nueve regresiones Angular enfocadas
incluyen lista reabierta/serializacion, roles accesibles, foco, deshabilitado y DOM360px
sin desbordamiento horizontal de controles o palabra larga. Hashes de salida y vigencia
de la produccion anterior verificados; build final posterior a la correccion de listas.
Las omisiones son casos PostgreSQL/Inno opt-in; no acreditan SQL real, antivirus real,
homologacion cliente ni AA integral. No se opero la instalacion del usuario.

## 50. Oleadas P0 P1 P2 Para rc27 (2026-12-07)

Ampliacion autorizada por el titular sobre feature/desktop-app: endurecimiento Desktop,
Web y nucleo compartido sin operar instalacion del usuario, Programs/OCOTE Desktop ni
database/data. Trabajo sobre fc2ef1f; el cierre documental de acta49 preexistente se
conserva. Sin commits, keygen, instalacion EXE ni migraciones/SQL real. Pruebas PG0,
PGPASSWORD retirado del entorno y procesos nativos solo en temporales sinteticos.
No se construyo rc27/EXE: los builds de esta pasada son exclusivamente Angular.

### P0 Estabilidad Y Recuperacion

- delivery_operations.authenticate_reopen separa firma/HMAC/instancia/marker/backup
  antes de salud; reopen conserva ese contrato y agrega format ocote-reopening-v1.
  runtime_host --validate-reopen autentica sin iniciar PG ni retirar mantenimiento.
- managed_update.pending_reopening/resume_reopening y guided_upgrade ofrecen reanudar
  solo complete verificado del artefacto original, usando su config/estado/ancla. Se
  verifica bundle antes de ejecutar su Python; operador explicito, sin pedir passwords
  SQL para reabrir. Validacion negativa no inicia RuntimeSession ni retira pending.
  Se cierra host antes de archivar pending y confirmar binding con commit_transition.
  El instalador comprueba pendientes antes de sustituir payload; no adapta un recibo
  antiguo a un artefacto nuevo. Intentos sin complete requieren diagnostico, no reset.
- Web reabrir admite perfil objetivo de pending si state/TLS/logs/origen/puerto/proxy
  permanecen iguales; verifica ese perfil y solo lo confirma tras reopen. Conserva
  supervision externa de API/workers y no adopta el modelo Desktop.
- ensure_started incorpora on_started bajo postgres-start.lock: tras spawn parcial,
  tambien en excepcion, verifica PID/PGDATA/puerto/ejecutable y notifica propiedad al
  OwnedPostgres del host. Un PG preexistente no se adopta. Cierre propio sigue fast/wait.
- stop_running prioriza IPC y espera; Python vivo restante bloquea copia sin terminarlo.
  El flujo de instalacion ya no usa TerminateProcess para runtime ni escala PG a
  immediate. El helper puntual historico stop_owned_python permanece con sus guardas,
  pero no es invocado por stop_running. PG fuera del host solo admite fast; timeout
  conserva estado y exige diagnostico, nunca borrar PID.
- AuxiliaryJob Win32 solo acepta chrome/msedge con perfil UUID bajo desktop/browser-profile.
  Se crea suspendido, se asigna al Job KILL_ON_JOB_CLOSE y se reanuda. No se asigna
  Python/runtime_host/PG/pg_ctl/migraciones/backups a ese Job. BrowserSession espera
  procesos del Job, no solo ventana; instalador detecta procesos con perfil propio.
- check_disk_budget reserva tres huellas de payload mas max(tres tamanos de cluster,
  1GiB). managed_cluster_size cuenta metadata solo del PGDATA gestionado sin enlaces.
  El control ocurre en PrepareToInstall mediante helper antes de copiar binarios;
  el propio helper temporal ya debe poder extraerse. Falta espacio: mensaje en espanol.
- remove_obsolete_binary_files verifica inventario anterior completo y retira solo
  archivos obsoletos conocidos de python/desktop/delivery con hash anterior igual.
  Rechaza datos inesperados, no elimina archivos desconocidos ni toca estado. No es
  una transaccion atomica de toda la instalacion: cortes durante Inno siguen exigiendo
  reparacion de binarios y ensayo real, sin restaurar datos automaticamente.
- promote_directory reintenta hasta5 veces bloqueos PermissionError/WinError5/32,
  con backoff50/100/150/200ms; nunca fusiona o sobrescribe una salida existente.
- operation_budget aplica1800s al upgrade Desktop y120s a reopen, con checkpoints en
  fronteras de quiet/pg_run. El limite de upgrade es cooperativo: espera la operacion
  transaccional en curso y rechaza la siguiente etapa segura, no mata SQL al vencer.
  Los limites nativos preexistentes siguen vigentes; no es un deadline duro universal.

Gate P0 antes de P1: Ruff aprobado y258 aprobadas/2 omitidas/1 advertencia en252.22s.
Se actualizaron fixtures al contrato real de manifiesto/disco; no se relajaron firmas.

### P1 Recursos Y Arranque

- portable_postgres.desktop_profile es ContextVar acotado, exclusivo del host Desktop:
  shared_buffers32MB/max_connections20/work_mem2MB/maintenance_work_mem16MB/
  max_parallel_workers0/wal_buffers4MB. fsync/synchronous_commit/full_page_writes y
  autovacuum se fuerzan on. Overrides tipados/acotados; no SQL libre ni settings de
  negocio. Web conserva OPTIONS previo, no se reescribe postgresql.conf existente.
- Settings.runtime_channel distingue web/desktop; Desktop usa pool2/overflow0 y
  concurrenciaHTTP8, Web conserva pool3/overflow0 y concurrencia64 por defecto.
  db_pool_recycle1800s explicito; connect/statement/lock/idle timeouts conservados.
  DeliverySettings acepta los mismos limites tipados; Setup sellado conserva canal.
- prepare_payload.compile_backend_bytecode deriva CHECKED_HASH determinista desde
  backend/app y backend/tools del ZIP verificado. Caches quedan bajo desktop/
  backend-bytecode y runtime-inventory/offline-manifest/ancla/proof del EXE; no se
  altera el ZIP ni su manifiesto Web. install_backend_bytecode valida cache/source
  hashes, magic/flags/source_hash y mantiene **file** de las fuentes originales;
  Python -I -B lee caches y no escribe en arbol instalado. Caches faltantes en
  payloads antiguos conservan importacion normal, nunca fallback tras cache alterada.
- verify_release entrega su snapshot comprobado al VerifiedDistribution del mismo
  proceso, evitando un barrido completo consecutivo; check conserva comparacion antes
  de usar la recepcion. Ed25519 por apertura y deep-on-change siguen intactos.
- close_profile borra solo UUID del perfil exclusivo tras confirmar procesos0.
  Si la retirada falla, queda recibo de perfil cerrado; clean_closed_profiles reintenta
  solo esos recibos. Perfiles antiguos sin recibo no se asumen huerfanos ni se borran.
- rotate_technical_log limita launcher.log/desktop-upgrade.log a2MiB/14dias y3 archivos
  rotados; bloqueo transitorio conserva log. No aplica a recibos, vault, auditoria,
  evidencias ni logs PostgreSQL. No instala tareas ni residentes de limpieza.
- PG no se paraleliza: read_bootstrap/delivery_runtime siguen cargando contratos del
  backend. Se conserva la frontera de propiedad/cancelacion antes de iniciar PG;
  separar ese bootstrap requiere otro contrato ensayado, no un hilo optimista.

Gate P1 antes de P2: Ruff aprobado y264 aprobadas/2 omitidas/1 advertencia en233.08s.
No se acredita objetivo40-80MB ni arranque tras reinicio por pruebas sinteticas.

### P2 Backend Y Frontend

- operations.progress_batch agrupa avances por lote con subconsulta de subtareas y
  AVG/CASE; conserva proporcion completed/total,100 solo cerrado sin subtareas y
  null para grupos vacios. Listados planes/objetivos usan un agregado para la pagina,
  no otro SELECT por fila ni materializacion de todas sus tareas en Python.
- collaboration.task_indicators_batch consulta dependencias agrupadas y todos los
  intervalos del lote en dos consultas; conserva scope de predecesoras y union de
  intervalos solapados. tasks y analytics.collect propagan indicadores precargados.
  Tests comprueban SQL PostgreSQL compilado y numero de consultas, no ejecucion PG real.
- monitor_identity mantiene exists exacto por peticion: cachearlo permitiria una ventana
  de escrituras durante mantenimiento. Se optimiza lo que no rebaja ese fail-closed.
- tabular.report_output usa spool262144bytes en directorio privado, rechaza crecimiento
  durante escritura; PDF/XLSX tienen dos slots de renderizado y429 al saturar.
  OpenPyXL cierra hojas/ZIP explicitamente incluso al superar limite. ExportResponse
  pasa respuestas >256KiB a temporal privado, transmite bloques64KiB y limpia al
  completar/desconectar/cancelar; fallo de transporte conserva auditoria shielded.
  Filas siguen limitadas; AEAD/columna cifrada y JSON/base64 existentes requieren aun
  materializar buffers finales. No se anuncia streaming extremo-a-extremo ni consumo
  RAM constante de importaciones o del arbol de ReportLab/OpenPyXL.
- Api.all ahora rechaza >1000 filas sin truncar ni inventar resultados; no sustituye
  todos los selectores por busqueda remota. Api.get/command aceptan AbortSignal real;
  Tasks/Execution/Analytics/Search abortan lecturas obsoletas y al destruirse. No se
  agrega cancelacion automatica a escrituras de negocio ya enviadas.
- Los39 componentes de aplicacion usan OnPush; Signals, permisos,409 y comandos
  conservados por286 pruebas DOM. Mapas de responsables/etapas/grupos y formateadores
  reutilizados sustituyen busquedas/formateadores por fila en tareas/Timeline.
- Analytics carga solo el panel paginado. vis-timeline pasa a import dinamico solo
  cuando se muestra Timeline, no al abrir Kanban. Se destruye fuera de NgZone;
  ECharts conserva cleanup de su directiva. CDK virtualiza columnas Kanban acumulativas
  con items250px/viewport520px, track estable, botones accesibles y drag-drop existente.
  Todas las peticiones del ensayo visual fueron interceptadas, sin API real.
- npm run build delega al runner Architect de produccion ya existente: success=true,
  typecheck/presupuestos intactos y cierre explicito. El primer ng build genero bundle
  pero quedo vivo; se cerro solo ese proceso propio y no se conto como gate exitoso.

### Verificaciones Y Comparativas

| Gate                                                            | Resultado final                                                                     |
| --------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Ruff backend desktop packaging                                  | aprobado                                                                            |
| pip check                                                       | No broken requirements found                                                        |
| Pytest solicitado + operaciones/execution/analytics/F9/delivery | 647 aprobadas,47 omitidas,0 errores/fallos;151.873s                                 |
| Angular ChromeHeadless                                          | 286/286;10.135s ultima ejecucion                                                    |
| npm run build                                                   | production Architect success=true;59 archivos;453.40kB iniciales;20.963s generacion |
| Visual sintetico1280/360                                        | 6 capturas/52 peticiones interceptadas/0 errores                                    |
| Rutas protegidas                                                | sin diferencias                                                                     |

JUnit externo: TEMP/ocote-rc27-backend-gate.xml,694 casos totales. Omitidas las pruebas
PG opt-in e Inno/SQL reales; no se convierten en aprobadas. Advertencias de dependencias
SSO/Starlette y fixtures ZIP conocidas no son homologacion ni remediacion de locks.
Tareas reproducibles rc27 en .vscode/tasks.json; driver nuevo packaging/rc27_visual.cjs
reutiliza por AST el visual F12 sin modificar helpers historicos. Primeros ensayos
visuales conservaron fallos de fixture setup-mode/race de logo y una espera CDP;
driver acotado/corregido y ensayos propios cerrados. No confianza TLS instalada.

Comparaciones comprobables, no benchmark de PostgreSQL ni SLA de arranque frio:

| Recorrido                                  | Antes                             | Despues                                             |
| ------------------------------------------ | --------------------------------- | --------------------------------------------------- |
| Agregado de pagina50 planes                | hasta50 agregados adicionales     | 1 agregado por lote                                 |
| Indicadores200 tareas, dos modulos activos | hasta400 consultas de indicadores | 2 consultas por lote, mas flags/reloj compartidos   |
| Paginar un panel analitico                 | 2 peticiones                      | 1 peticion                                          |
| Kanban con200 tarjetas cargadas            | 200 articulos DOM                 | 7 iniciales/5 tras scroll,1280 y360px               |
| Componentes OnPush                         | 0/39                              | 39/39                                               |
| Bytecode backend distribuido               | sin caches derivadas              | CHECKED_HASH determinista/source-bound inventariado |

Visual verifico contraste y ausencia de overflow de pagina; inspeccion manual de
capturas confirma logos/layout. No se hizo piloto de arrastre nativo entre columnas,
reemplazo Inno ante corte electrico/Defender real, reinicio fisico ni tuningPG bajo carga.
Versiones anteriores instaladas no se modificaron; ninguna entrega rc26 adquiere estos
cambios automaticamente. El presupuesto SQL cooperativo, los buffers finales AEAD y
catalogos con limite explicito son limites tecnicos declarados, no garantias absolutas.

### Revision Y Construccion Posterior

Antes de commit revisar diff completo, especialmente el cierre documental acta49
preexistente. No actualizar dependencias ni protected paths para construir. Desde la
raiz ocoteApp/Git Bash, solo despues de revision del titular:

```bash
git branch --show-current
git diff --check
git diff --name-only --relative -- scripts backend/alembic/versions public/logos package-lock.json backend/requirements.lock
git add -- .vscode/tasks.json package.json desktop packaging backend/app backend/tools/delivery.py backend/tools/delivery_runtime.py backend/tools/delivery_operations.py backend/tools/delivery_upgrade.py backend/tests src/app docs/03-estado-actual-y-roadmap.md docs/05-paquetizacion-instalacion-y-actualizaciones.md
git diff --cached --stat
git commit -m "feat(desktop): endurecer ciclo y recursos con optimizaciones compartidas rc27"
git status --short
bash packaging/build-desktop.sh v1.2.0-rc27
```

Rama esperada feature/desktop-app; no crear/cambiar rama por estos comandos. El build
normal exige checkout limpio y salida rc27 nueva; si ya existe, elegir otra version,
nunca sobrescribir evidencia. No keygen, tag, push ni instalacion por este runbook.
Salida prevista ~/OCOTE-Releases/v1.2.0-rc27/desktop/OCOTE-Setup.exe con firma/proof.
Revisar instalador y gates reales aislados antes de operar el perfil del titular.

## 49. Reopen rc25 Y Recuperacion Pendiente (2026-12-06)

### Reapertura Autorizada Y Completada (2026-12-07)

El titular autoriza exclusivamente reabrir el intento rc25 e2f37ea5ec5d46ee87225dc0aa37ca48
y confirmar su vinculo, sin repetir upgrade ni retirar marcas a mano. Operador indicado
explicitamente: LUIS ANGEL VALLEJO. rc26 ya construido por el titular, no instalado.
Fuentes bootstrap/launcher/runtime_host/managed_update del checkout comparadas con
desktop_sources del proof rc26 y commit fc2ef1f92200f4b24276cab4ceb94472ef918333;
firma/huella EXE rc26 verificadas contra la publica previamente autorizada, sin ejecutar EXE.

Coordinador externo temporal, no cambio de codigo del repositorio: autentica complete
con HMAC/raiz DPAPI dentro del proceso, verifica instancia/head/marker/ZIP/firma rc25,
rutas/estado/TLS, ausencia de procesos propios y puertos libres antes de iniciar.
Conserva copia privada de config/binding/pending/config temporal/maintenance/complete/
failure en desktop-installation/reopen-recovery-7375162941b0405faf2c72f0abcd3c64.
Autorizacion y hashes previos quedan en authorization.json de ese directorio.
El primer preflight externo se detuvo por conversion redundante de Version, sin iniciar
servicios ni modificar instalacion; corregido y preflight repetido/aprobado antes de ejecutar.

RuntimeSession corregido inicia solo host temporal rc25 con allow_maintenance=True y
stdin abierto; salud real live200/ready200 y TLS CERT_REQUIRED/hostname. Subproceso
runtime_host --reopen usa config2912/evidenciae2f3 originales y JSON con solo operador;
delivery_operations.reopen autentica recibo/mantenimiento, valida salud y archiva
maintenance en e2f3/reopened-maintenance.json, generando e2f3/reopen.json. Reporta
sql_connections_opened=0; el runtime realiza sus consultas normales de salud, no upgrade,
migracion, restore, captura administrativa, seeds ni escrituras SQL manuales.

STOP cooperativo confirma HTTP202ms, pool0ms, PostgreSQL fast293ms y salida0/complete.
Sin listeners HTTP/PG, postmaster.pid, mutex/IPC ni procesos Python/PG propios residuales.
Solo tras ese cierre, el coordinador compara pending exacto y lo archiva en
e2f3/desktop-update.completed.json; plan_transition/commit_transition confirman rc25
en desktop-config y desktop-binding, sin reaplicar SQL. Backup/config/binding previos
conservados por las primitivas normales. No mantenimiento ni rebind pendiente restantes.

Verificacion independiente en proceso nuevo confirma HMAC de complete, hash de
reopened-maintenance igual al recibo original, reopen/instancia/head/artefacto/request
coherentes, pending archivado identico al original y binding1.2.0rc25/config hash vigente.
Instancia1e12ffc0-c54f-4fcd-9fbd-51fb26ed4fe7/head20261130_0012 intactos. Hashes de
bootstrap DPAPI, sealed, raiz/anchor/TLS y evidencias/backup cifrado originales intactos;
no equivale a nuevo snapshot integral de filas o restore probado en esta pasada.
Puertos libres/procesos0/PID ausente/instance.json ausente confirmados independientemente.

Recibo adicional reopen-recovery-7375162941b0405faf2c72f0abcd3c64/complete.json declara
rc25_reopened_and_bound con referencia al reopen real, tiempos y preservacion.
failure.json historico e2f3 se conserva sin reescribirlo. Esta documentacion es posterior
al build rc26 y queda separada de firma/proof; no commit, keygen, EXE ni nuevo build.
El titular ya puede instalar rc26 eligiendo Actualizar conservando datos; sera otro
intento con su propio protocolo/backup/recibo, nunca reutilizar e2f3 como upgrade rc26.

### Diagnostico Y Plan Historicos

El titular reporta fallo de reapertura tras actualizar conservando datos y exige
LOCALAPPDATA/OCOTE estrictamente de solo lectura. Solo se enumeraron metadatos y
campos publicos de recibos/logs; no se leyeron bootstrap/master DPAPI, claves,
contrasenas, backups cifrados ni paginas PGDATA. Ningun SQL, servicio, instalador,
build, keygen o commit ejecutado. Los tests usan estado/credenciales sinteticos en
temporales y los hijos nativos reciben otro LOCALAPPDATA. Al finalizar,39 elementos
inmediatos del intento/state conservan nombres, tamanos, creacion y mtime.

### Causa Exacta

HEAD df8797f introduce --verification-cache en RuntimeSession.command calculado desde
log_path.parent/verification. La sesion temporal de perform_upgrade usa el config
desktop-installation/upgrade-config-2912f2e8a6594149b9aa0a56aa6ed744.json y el log
desktop-installation/desktop-upgrade.log. Enviaba desktop-installation/verification,
pero el CLI exige config.parent/desktop/verification, es decir
desktop-installation/desktop/verification. Rechazo antes de run/APP_MANIFEST: no
se habia activado el lector temprano STOP ni verificado una recepcion DPAPI. El
subproceso --reopen con JSON/EOF usa update_from_stdin, no el lector runtime STOP.
No fueron esos mecanismos ni los imports diferidos la causa del intento observado.

El log de upgrade registra HOST_SPAWN a2026-12-07T05:04:28.341523Z y luego
DESKTOP_UNAVAILABLE:RUNTIME_START:DESKTOP_RUNTIME_FAILED, sin APP_MANIFEST nuevo;
failure se escribe a05:04:28.712Z. El ValueError DESKTOP_VERIFICATION_PATH no tenia
atributo code y se reducia a DESKTOP_RUNTIME_FAILED. El finally session.close lanzaba
STOP_FAILED por retorno1 y sustituia el fallo primario; update_code no reconoce ese
nombre sin prefijo y producia DESKTOP_UPDATE_FAILED. Las pruebas anteriores sustituian
RuntimeSession por un doble y no ejercitaban su comando/CLI con config temporal.

### Estado Observado

Intento exacto desktop-installation/upgrade-e2f37ea5ec5d46ee87225dc0aa37ca48:
complete.json declara verified_pending_reopening, source_revision/head0012,
backup head0012/verified_at2026-12-07T05:04:24.227583Z y restore_input
authenticated-decryption-of-encrypted-backup. No existe reopen.json. failure indica
phase=reopen/source_untouched=false/retryable=false: no corresponde repetir upgrade.
No se autentico su HMAC porque requeriria leer la raiz sellada prohibida en esta pasada.
El estado se describe segun recibos, no como nueva verificacion SQL/datos/restore.

sealed.json conserva instancia1e12ffc0-c54f-4fcd-9fbd-51fb26ed4fe7/head20261130_0012.
maintenance.json esta activo con la misma instancia/head y request_id
ea79bf53-1b8a-4827-a2df-491c95509590 del complete. desktop-update.pending.json conserva
version1.2.0rc25/config2912/evidenciae2f3. desktop-binding.json sigue1.2.0rc23: no
se completo la revinculacion de escritorio. El log PG no contiene ERROR/FATAL/PANIC;
ultimo database system is shut down a2026-12-06 23:04:27.531 hora del log y no existe
postgres-data/postmaster.pid. El titular informa cero procesos Python/PG; no se
iniciaron procesos reales del perfil para comprobarlo. UTC de archivos cruza al07;
se conservan las fechas originales, no se cambian por la fecha local de la solicitud.

Artefacto pendiente: ZIP SHA256
1b5793c559b11ff21707d8954b799a9bf3c02e58e84a877faa07c76b496b346e;
manifest SHA256752547fdd702407cad94fe1e1d3f8820f72b9b9c89931c672216573cba3c8086.
El ZIP rc26 no puede satisfacer el recibo rc25. El paquete verificado del intento
se conserva; no se reemplaza ni se altera para fingir compatibilidad de hashes.

### Inventario De Solo Lectura

Archivos del intento, todos regulares; tamanos en bytes, fechas UTC. Creacion coincide
con mtime salvo before.dump.enc (05:04:19.096Z) y verified-artifact.zip (05:04:26.144Z).
No se leyo contenido de master.dpapi ni del respaldo cifrado.

| Nombre                |    Bytes | mtime UTC 2026-12-07 |
| --------------------- | -------: | -------------------- |
| before-manifest.json  |      426 | 05:04:24.347Z        |
| before.dump.enc       |   548235 | 05:04:19.098Z        |
| before.dump.json      |      535 | 05:04:19.245Z        |
| complete.json         |     1094 | 05:04:26.132Z        |
| failure.json          |      259 | 05:04:28.712Z        |
| master.dpapi          |      262 | 05:04:17.045Z        |
| verified-artifact.zip | 57525768 | 05:04:26.211Z        |

Entradas inmediatas de state; todos archivos regulares salvo postgres-data, directorio.
Las entradas internas de PGDATA solo se enumeraron con metadata, sin leer sus bytes.

| Nombre                                                 | Bytes | mtime UTC                |
| ------------------------------------------------------ | ----: | ------------------------ |
| bootstrap.dpapi                                        |  3542 | 2026-12-04T17:43:14.267Z |
| desktop-runtime.log                                    | 49475 | 2026-12-04T19:24:27.987Z |
| desktop-safe-stop-4c71363ae5074942b0d1a6e6f5b74b05.log |    58 | 2026-12-04T17:52:53.746Z |
| desktop-safe-stop-7307081fb03a40d6b580a9bd1f1ee19e.log |    58 | 2026-12-04T19:24:28.334Z |
| desktop-safe-stop-81a9075d740e48bab7297a51142d65d8.log |    58 | 2026-12-07T05:04:27.560Z |
| desktop-safe-stop-82821adc121b4d93af5ea12a4788f911.log |    58 | 2026-12-04T19:16:45.993Z |
| desktop-safe-stop-8b91177a5a5241b59cba9c75a2c03464.log |    58 | 2026-12-04T19:17:04.390Z |
| desktop-safe-stop-ab0ec893f5ec45a885eb4ad7bf717e6c.log |    60 | 2026-12-04T17:48:45.406Z |
| desktop-safe-stop-da24f6e5d0fc4aa8bab9301bd09d29ed.log |    58 | 2026-12-04T17:55:00.328Z |
| initdb-8886beaee79b48c1a6604d638f9c5f57.log            |  1133 | 2026-12-04T17:43:00.459Z |
| installing.json                                        |   156 | 2026-12-04T17:43:07.932Z |
| maintenance.json                                       |   206 | 2026-12-07T05:04:16.912Z |
| paired.json                                            |    19 | 2026-12-04T17:41:16.090Z |
| pg-runtime-start-043424239682466c938e58dc2f9c8483.log  |    54 | 2026-12-04T19:16:34.040Z |
| pg-runtime-start-46b4eafebd8343c488b7ad2f4cac64a9.log  |    54 | 2026-12-04T17:52:01.334Z |
| pg-runtime-start-a278d735e5364f6cae348eaf714bafb3.log  |    55 | 2026-12-04T17:53:36.702Z |
| pg-runtime-start-a2cf3f6f29a040c3995b6f886bd0dd4e.log  |    54 | 2026-12-04T19:16:52.639Z |
| pg-runtime-start-caf2d3154ac4445fba506c8b1b5733a2.log  |    54 | 2026-12-04T19:17:21.785Z |
| pg-runtime-start-ccf2e6f5f12c47efb1f5cc1697c96113.log  |    55 | 2026-12-07T05:04:10.091Z |
| pg-start-2112eb192d9142bd9794bab687f127ed.log          |    54 | 2026-12-04T17:43:02.027Z |
| pg-status-14af8f873f974d61b59344ca8f050214.log         |    27 | 2026-12-04T19:16:51.468Z |
| pg-status-1b00e9fa737040debdeaeaeca7ec1829.log         |   440 | 2026-12-04T17:43:15.974Z |
| pg-status-2196128e57cd473c80104f416f940f64.log         |    27 | 2026-12-04T19:16:32.584Z |
| pg-status-264f36f20c7f4126a75ce4c40ea43ab2.log         |    27 | 2026-12-04T17:52:00.039Z |
| pg-status-41dd5a6c555047f29159724b467bf570.log         |    27 | 2026-12-04T19:17:20.444Z |
| pg-status-9257440b0b464e57bdf96dc3ded59d77.log         |    27 | 2026-12-04T17:53:34.438Z |
| pg-status-d6577076644146d699bffcc7a1beb4f0.log         |    27 | 2026-12-07T05:04:08.306Z |
| portable-postgres.json                                 |   184 | 2026-12-04T17:43:04.108Z |
| postgres-data (directorio)                             |     0 | 2026-12-07T05:04:27.528Z |
| postgres-server.log                                    |  9988 | 2026-12-07T05:04:27.528Z |
| prepared.json                                          |   159 | 2026-12-04T17:41:02.827Z |
| sealed.json                                            |   150 | 2026-12-04T17:43:14.461Z |

desktop-update.pending.json pertenece a desktop-installation, no a state. Solo se
leyeron sus version/config/evidence publicos; no se leyo el material de conexion.

### Correccion Y Gates

RuntimeSession liga cache a config.parent/desktop/verification, independiente del log.
CLI conserva codigo DESKTOP_VERIFICATION_PATH y clasifica rechazos de manifiesto,
inventario/estado/TLS/ACL/imports por etapa sin mensaje privado. El lector une el hilo
stdout brevemente al detectar salida para no perder el ultimo error emitido.
perform_upgrade conserva el fallo primario ante fallo de close, agrega cleanup_code
seguro y escribe la misma causa en failure.json/launcher.log. Errores conocidos de
recibo/HMAC/salud/TLS y nombres runtime sin prefijo reciben codigos especificos;
causas desconocidas quedan DESKTOP_REOPEN_FAILED, nunca se imprime excepcion cruda.
No se cambia bootstrap ni tools.delivery ni sus mecanismos criptograficos.

Regresion nueva usa RuntimeSession/CLI y proceso real con stdin abierto/STOP temprano,
DPAPI CurrentUser, Ed25519, TLS loopback y delivery_operations.reopen/HMAC reales.
Solo aplicacion servida/SQL/payload Python son sinteticos; no certifica PG real ni
instalacion. Casos: reopen completo, ruta cache rechazada antes de APP_MANIFEST y MAC
alterado con mantenimiento retenido. Cubre tambien fallo de cierre sin ocultar causa,
estado conservado y ausencia de texto privado en recibo/log. Suite solicitada250
aprobadas/2 omitidas/1 advertencia en89.19s; omitidas SQL/Inno reales opt-in. Ruff
backend/desktop/packaging, pip check y git diff --check aprobados. Protegidos y
backend/tools sin diferencias. Sin EXE rc26 construido ni recuperacion ejecutada.

### Plan Seguro Para La Instancia

Este plan no cambia la autorizacion de solo lectura actual. Operar el perfil requiere
otra autorizacion explicita del titular. No instalar rc26 primero ni borrar mantenimiento,
pending, state o PID; no repetir upgrade/restore sobre el intento completo.

1. Construir/verificar rc26 en salida nueva con fuentes corregidas congeladas y firma/proof,
   sin keygen ni commit. Con Git sucio, solo build --working-tree-pilot autorizado; conservar
   el paquete rc25 del intento y sus firmas. Aun no ejecutar el EXE rc26 sobre el perfil.
2. Autorizar una recuperacion controlada de e2f37ea5ec5d46ee87225dc0aa37ca48. Antes de mutar,
   conservar una copia privada de evidencia/configuracion por el procedimiento aprobado y
   verificar ausencia de procesos propios/escritores, identidad del cluster y rutas sin
   enlaces. No abrir Setup ni regenerar raiz/TLS/usuarios. Si hay un proceso, STOP verificado,
   nunca fuerza/borrado de PID.
3. Usar el helper corregido de las fuentes exactas aprobadas de rc26 fuera de la carpeta
   instalada, sobre el config temporal2912 y evidencia e2f3 originales. Verificar firma,
   hashes rc25/instancia/head y autenticar complete con la raiz sellada solo dentro del
   proceso autorizado, sin exponer secretos. Si el ZIP instalado ya cambio, detenerse:
   preparar una distribucion rc25 aislada desde verified-artifact.zip con firma/ancla
   aprobadas, nunca retocar el recibo para aceptar rc26.
4. Iniciar RuntimeSession con allow_maintenance=True sobre ese config, cache
   desktop-installation/desktop/verification y pipe stdin abierto. No usar el icono normal,
   que falla cerrado por mantenimiento. Esperar salud TLS/instancia/manifiesto correctos.
5. Invocar runtime_host --config CONFIG2912 --reopen --evidence E2F3; stdin contiene solo
   JSON con operador humano explicito. No requiere passwords administrativos ni nuevo
   upgrade. La rama de reopen autentica recibo/mantenimiento, valida salud y archiva
   maintenance solo al aprobar; debe producir reopen.json. No renombrar maintenance a mano.
6. Enviar STOP por RuntimeSession y comprobar HTTP -> pool -> PG propio/fast, salida0 y
   ausencia de procesos/PID. Ante timeout, conservar cierre pendiente/evidencia; no forzar.
7. Solo con reopen.json autentico y cierre verificado, el orquestador controlado compara
   pending original (version/config/evidence exactos), lo archiva en
   E2F3/desktop-update.completed.json y usa plan_transition/commit_transition con ese recibo
   para confirmar rc25 sin reaplicar SQL. No hacer estos movimientos en Explorer. La ruta
   normal perform_upgrade no reanuda un pending: esta orquestacion debe prepararse/validarse
   antes de operar el perfil; no se presenta aqui como comando automatico ya disponible.
8. Ya fuera de mantenimiento y con binding rc25 coherente, instalar rc26 con Actualizar
   conservando mis datos. Es otro intento/backup/restore/recibo, no renombrar e2f3 como rc26.
   Verificar login y cierre/reapertura. Configuracion/TLS/vault/usuarios/datos previos se
   conservan; cualquier fallo conserva marcas y exige diagnostico, no reset.

## 48. Arranque Desktop Cancelable Y Recepcion Rapida (2026-12-06)

El titular solicita auditoria integral tras arranque frio superior a60s y pythonw sin
ventana al cancelar. Diagnostico entregado antes de editar; cambios solo en fuentes,
tests y documentos. No commit/keygen/build/EXE/instalacion/SQL/servicios ni modificacion
del perfil del operador. rc23 y sus firmas/proof permanecen inmutables: no contienen
estas correcciones. Una entrega posterior requiere otra version y autorizacion.

### Diagnostico Previo Medido

Medicion real sobre archivos instalados, sin iniciar PG/HTTP: verify_launcher58.18ms;
importar/crear/destruir Tk1480.39ms; verify_bundle28089.69ms, de los cuales python/
27873.91ms, desktop/17ms y delivery/137.41ms; verify_artifact3267.11ms;
snapshot metadata1178.82ms/12403 entradas; ACL existentes9.27-11.21ms;
installation_state5.10ms; validate_tls563.06ms; IPC autenticado30.54ms/STARTING.
verify_release52611.39ms, arbol extraido52374.93ms. Import app.main del backend
instalado en proceso nuevo14970.47ms; cargaba Authlib/LDAP/SAML y motores PDF/XLSX.
Tiempos inclusivos: no sumar funciones con sus subtareas.

Ultima sesion real del log, hasta READY10663ms: APP_MANIFEST0,
RUNTIME_IMPORTS1603, STATE_CLASSIFICATION5709, RUNTIME_BUILD5939,
HTTP_START9729, READY10663. Deltas: manifiesto1603ms, imports4106ms,
estado/DPAPI230ms, runtime-build3790ms y HTTP/readiness934ms. Ese registro no separa
ensure_started/pg_ctl/runtime_app: atribuirles tiempos exclusivos seria inventarlos.
La sesion cerro HTTP2144ms/pool1ms/PG351ms. No se repitio contra la BD del operador.

No se reinicio el equipo ni se vacio cache del SO: procesos nuevos no equivalen a
disco frio. No existe instrumentacion del intervalo >60s reportado anterior a
APP_MANIFEST; no se puede reconstruir su desglose exacto retrospectivamente.
Las mediciones anteriores son muestras de esta maquina, no percentiles ni SLA.

### Causa Y Correccion Del Ciclo

Durante preflight el splash no tenia WM_DELETE_WINDOW: Tk podia destruir el Toplevel
sin cancelar el trabajador ni wait_variable del root oculto. El poll intentaba usar
el splash destruido y podia abortar antes de consumir resultado/error: proceso sin
ventana, cola pendiente y mutex/IPC retenidos hasta finally. Tras preflight, la X era
explicitamente un no-op. acquire convertia cualquier fallo IPC en STARTING y ReopenWait
consideraba STARTING/RUNNING enfocados sin comprobar respuesta del hilo UI ni ventana.
Ese camino explica el bloqueo; no se inspecciono ni termino el PID reportado.

X ahora establece el mismo threading.Event del preflight y RuntimeSession; no destruye
la ventana antes del cierre. Inventario/SHA256/ZIP comprueban cancelacion por entrada
y bloque; la espera UI se cancela y join del trabajador daemon se limita a1s antes de
salir del proceso sin host. Cancelacion antes del spawn bloquea tambien hijos tardios.
El host CLI lee STOP antes del manifiesto/imports; puede terminar su propio Python con
codigo0 exclusivamente antes de entrar en RUNTIME_BUILD, cuando aun no puede haber PG.
Un lock sincroniza esa frontera. Despues conserva STOP/HTTP -> dispose -> pg_ctl fast
del PG propio con identidad verificada, nunca fuerza postgres.exe ni borra PID.

IPC PROBE tiene conexion200ms/respuesta500ms y exige confirmacion del hilo Tk en350ms
con ventana visible. RUNNING sano se enfoca sin reiniciar servicios; STARTING sin
ventana/no respuesta ofrece solicitar STOP autenticado y reintentar. Si no responde,
avisa recuperacion pendiente/soporte, no libera un mutex vivo por asumirlo huerfano.
Un registro antiguo sin mutex vivo se reemplaza solo tras adquirir la reserva Win32.
CLOSING/STOP_PENDING mantiene espera visible hasta12s; no duplica runtime. close une
el hilo IPC y libera socket/registro/handle. Cierre pendiente conserva ventana visible.
El presupuesto <2s se prueba para cancelacion pre-runtime, no se promete sobre PG activo
o I/O nativo no interrumpible; fast/wait sigue pudiendo tardar10s y debe conservarse.

### Verificacion Y Rendimiento

Recepcion DPAPI CurrentUser privada en desktop/verification, ligada a ruta absoluta,
inventario autentico y metadata por entrada (size/mtime_ns/ctime_ns/ino/tipo/atributos).
Cache ausente/invalida/cambio obliga hashing profundo y comparacion antes de promover
otra recepcion atomica. Ed25519/manifest del ZIP se verifica en cada apertura; el SHA
del ZIP procede del inventario previamente verificado, no de una huella CLI suelta.
El host hace su comprobacion independiente antes de importar backend. Verificador
tradicional/upgrade/CLI independientes conservan hashing completo.

Alcance del bundle igual al anterior: python/desktop/delivery y manifiestos/SBOM/
inventario; archivos raiz del desinstalador no son runtime ni se importan. Extras dentro
del runtime, enlaces/junctions, colisiones y cambios rechazan. Metadata de directorios
conserva identidad/tipo/atributos, no size/mtime: Windows puede terminar de reflejar
creaciones entre barridos sin que haya cambios de archivos. Cada componente de ruta
se valida al recorrerlo, sin repetir validacion de todos sus ancestros por archivo.

Garantia reducida explicita: la ruta rapida autentica el manifiesto firmado y detecta
cambios ordinarios de metadata; no prueba otra vez todos los bytes ni protege contra
un atacante con la misma cuenta que restaure metadata/controle DPAPI/Python/ancla.
El ancla offline/CPython/desktop sigue confiando en la procedencia del EXE como antes;
no se inventa una firma Ed25519 nueva del offline-manifest. Primera apertura o cambio
todavia requiere verificacion profunda, cancelable. No se ejecuta validacion diferida
en segundo plano ni se deja un verificador residente al cerrar.

Muestra final real, cache DPAPI temporal externa y archivos instalados intactos:
primera activate_bundle28298.57ms/verify_release6376.83ms; recepcion ordinaria:
activate_bundle1807.01 y2187.18ms, firma incluida; verify_release1747.47 y1915.44ms.
Comparacion separada de app.main con mismo Python3.13.12 y bibliotecas instaladas:
backend anterior8663.76ms frente a fuentes actuales4354.06ms en procesos nuevos.
No se suman estos resultados como tiempo completo al login ni como arranque frio.

Imports opcionales Authlib/LDAP/SAML/OpenPyXL/ReportLab pasan a su protocolo/formato;
app.main conserva todos los routers/contratos. El warning Authlib no se oculta: queda
diferido hasta OIDC. prepare_payload mantiene CHECKED_HASH/inventario completo y ancla,
agrega politica de apertura descriptiva; no cambia el ZIP/contrato de tools.delivery.
No se paraleliza PG con imports: read_bootstrap sigue acoplado a delivery_runtime;
se prioriza validar estado/cancelacion antes de arrancar PG sin reescribir Web.

### Gates Y Limites

Suite solicitada Desktop/packaging241 aprobadas/2 omitidas/1 advertencia en97.29s,
sin PGPASSWORD y OCOTE_RUN_PG_TESTS=0. Omitidas: SQL portable e Inno reales opt-in.
F11/F12 completas223 aprobadas/12 advertencias en17.89s; protocolos OIDC/SAML/LDAP,
imports CSV/XLSX y PDF intactos. Ruff backend/desktop/packaging, pip check y
git diff --check aprobados; sin diferencias en rutas protegidas ni backend/tools.
Pruebas nuevas: X/preflight/liberacion; proceso Python
real cancelado durante verificacion en <2s; mutex/IPC nativos abrir-enfocar(<1s)-cerrar-
reabrir sin residuos; ausencia de ventana no silenciosa; DPAPI/deep-on-change/firma por
apertura; alcance Inno; proceso nuevo sin motores opcionales al importar app.main.

X/foco del splash usan event loop simulado; foco nativo de Chromium y ciclo completo con
PG real no se acreditan por estos tests. Meta de pocos segundos tras reinicio sigue
pendiente de piloto frio con nueva entrega autorizada. Mediciones no modificaron
configuracion/TLS/checkpoints ni arrancaron PG/HTTP; recibos temporales retirados.
Scripts/migraciones/logos/locks y backend/tools intactos. Excepciones no renovadas.

## 47. Ciclo Desktop Y Actualizaciones Sucesivas (2026-12-04)

**Entrega local final rc23 construida y verificada:**
OCOTE-Releases/v1.2.0-rc23/desktop contiene EXE116051212 bytes, firma Ed25519 desprendida,
publica, huella y proof. EXE SHA256
0e7d28955e52644351ea0be6719f37c6bf2d33c399319b4e91b009cbf0b8ac5f;
ZIP SHA2560841639620fb5711668cf7eeb3ae2a06eb29f182f095f68508f5b82f8b080fa6,
proof working-tree-pilot/huella6d820fe53f83afd2332801f131305e68dc8b568037e27ead0b36fce52d4496de.
Pipeline completo Ruff/pip/PG0/Architect/package/sign/payload/ISCC/promocion aprobado
con fuentes congeladas; verificador independiente confirma firma, huella y fuentes
desktop exactas. Protecciones PGDATA ajeno y upgrade SQL activo incluidas. Sin commit,
publicacion ni Authenticode. Ciclo Inno local y SQL aprobados como se detalla debajo;
la instalacion sobre datos del operador permanece para su prueba, no se ejecuto aqui.
Esta documentacion final es posterior al build y queda separada del ZIP/proof/firma.
No se reescribe evidencia firmada para declarar cierre.

Gates finales independientes: PG01033 aprobadas/111 omitidas/13 advertencias en96.12s;
Ruff backend/desktop/packaging y pip check aprobados. Diagnostico Win32 de solo lectura
confirma0 procesos propios en9 perfiles de ensayo; cluster de desarrollo/perfil del
operador no administrados. Las carpetas de evidencia y fallos historicos se conservan.

**Ciclo completo local aprobado:** JUnit OCOTE-Releases/desktop-lifecycle-mutex-final.xml
confirma1 prueba/0 errores/0 fallas/0 omitidas en3918.27s. Setup limpio con PG portable
0012, rc13->rc14 por IPC cooperativo, rc14->rc15 con host propio sin launcher, ambos
upgrades con backup cifrado/restore autenticado/no-op/catalogo-seguridad-grants/preservacion
y reapertura; reparacion del mismo artefacto, desinstalacion y reinstalacion con datos,
bootstrap, vault y TLS conservados. Sin instalar confianza CA en SO ni GUI de cliente;
no homologa Authenticode, host cliente ni conectores. Perfil del operador no usado.
Complementos focales actuales: PGDATA canonico rechaza escape antes de abrir procesos;
--upgrade/--reopen activos bloquean terminacion antes de detener PG. Estas protecciones
aditivas no alteran el flujo normal ensayado;8 pruebas de cierre/proteccion y5 de PGDATA
aprobadas. Mutex nativo privado cubre observador, propietario, liberacion y abandono.
rc20/rc21 construidos y verificados; rc22 no promovido: gate de huella rechazo cambio
de fuentes en payload. Se conserva .build-work/f9f5ab336da0409088098cdf585e3b5c/failed.json,
no se desactiva gate ni se sobrescribe cache. Candidato final siguiente rc23 con fuentes
congeladas, pendiente de build/firma propio. Los errores historicos se conservan.

**Ciclo rc19 bloqueado en reserva Inno, no cerrado:** el reemplazo rc14 y la limpieza
de ensayo devolvieron1 en InitializeSetup/InitializeUninstall, antes de copiar o mutar
SQL. La existencia del mutex se confundia con propietario activo usando GetLastError.
AcquireInstallerMutex ahora adquiere propiedad con WaitForSingleObject, acepta abandono
Windows y libera ReleaseMutex/CloseHandle al terminar; otro propietario sigue bloqueado.
Prueba Inno minima real aprobada: handle observador permite instalar, propietario bloquea
y liberacion permite volver a instalar.25 regresiones installer/mutex y Ruff aprobados.
rc19 no se recomienda sobre datos del operador; nuevo candidato/ensayo rc20 pendientes.
No se retiran marcadores de mantenimiento ni se modifican datos del perfil real.

**Candidato rc19 construido, ciclo final aun en curso:** Win32 podia rechazar un proceso
que terminaba entre snapshot y QueryFullProcessImageNameW. Se corrige consultando salida
sobre el mismo handle con SYNCHRONIZE; un proceso vivo no verificable sigue bloqueando.
Regresiones de carrera y Python/pythonw reales aprobadas. Build normal sin commit
v1.2.0-rc19 completo: Ruff/pip/PG0/Architect/package/firma/payload/ISCC/promocion.
EXE SHA256420576d933e734336acc34a79105928f8fa2e130481f69cff42df5d6a7bc4e0d,
proof working-tree-pilot/huella8af0ca785ed482940bdbf2b628b1674d50fec72bfb7407f4e2a7202504b82d2a,
4057 bytecodes checked-hash; sin Authenticode ni publicacion. rc16/rc18 son historicos,
no el candidato final. Ensayo JUnit final en OCOTE-Releases/v1.2.0-rc19/desktop-lifecycle.xml
todavia pendiente; nunca declarar ciclo completo por el build. Documentacion de cierre
posterior se registra separada, sin alterar ZIP/proof/firma del candidato construido.

**SQL completo corregido y aprobado:** el restore del piloto usaba migrador contra una
extension btree_gist creada por postgres. Se demostro rechazo de propiedad y restore
administrativo en UUID aislada, sin privilegios nuevos del migrador. delivery_desktop
aporta credenciales administrativas solo al restore autenticado; origen/migraciones
siguen usando migrador. Nuevos codigos distinguen backup/restore/autenticacion/propiedad.
El comparador F11 no conocia los dos indices de0012: adapter del orquestador actual
normaliza exclusivamente casts constantes de esos indices, verifica catalogo completo
y tabla de verdad y conserva el comparador historico para el resto. Negativos de forma
y predicado rechazan alteraciones. Helpers/migraciones anteriores intactos.
El wrapper Alembic ahora usa engine.connect, pues env.py confirma su propio preflight;
engine.begin dejaba transaccion cerrada antes del no-op. Ensayo real completo aprobado
en105.90s: setup0012/credenciales/restores/cifrado autenticado/catalogo-seguridad/grants/
preservacion/no-op, mantenimiento retenido tras mutacion y PG cerrado por pg_ctl.
PG0 final1027 aprobadas/111 omitidas/13 advertencias, Ruff/pip check en verde.
Ciclo Inno definitivo en curso con IPC cooperativo y host propio sin launcher; no cerrar
por este resultado SQL aislado. rc16/rc17 anteriores no incluyen todas estas correcciones;
el siguiente candidato se construye con otra version y huella, nunca se sobrescriben.

Autorizacion del titular: corregir todo el ciclo desktop, compilar y ensayar en local,
sin commit ni perdida de datos. Perfil del operador y database/data no modificados;
ensayos SQL usan cluster nuevo y datos/passwords sinteticos, no produccion homologada.

Cierre ya no compara ZIP compartido nuevo contra release extraido antiguo. IPC invalido
permite verificar procesos Win32; Python solo se termina con ejecutable/script propios
y handle estable. PG exige PID/PGDATA/ejecutable/comando coincidentes: pg_ctl fast/wait,
ultimo recurso immediate sobre el mismo postmaster. No TerminateProcess de PG ni borrar
PID. Immediate conserva WAL y exige recuperacion al reiniciar, no equivale a cierre limpio.
Reemplazo no ejecuta hooks viejos ni WMI global; desinstalar conserva state/vault/instances.

Bootstrap acepta OWNER RIGHTS solo con propietario igual al SID actual; backend/evidence
ya tenia esa regla y permanece intacto. Everyone/enlaces siguen rechazados. Archivos de
intentos archivados se conservan. Informes mantienen etapa/codigo/tipo sin stderr/secrets.
SQL runtime/migrador se valida READ ONLY antes del upgrade; administrador separado crea
y retira ocote*f2_restore*<UUID> verificando cluster/OID/dueno/sesiones, sin FORCE ni
privilegios permanentes del migrador. Solo fallo temprano demostrado permite reintentar;
desconocido, backup/restore/reapertura fallidos conservan estado y mantenimiento.

Build normal conserva Git limpio; --working-tree-pilot admite solo desktop -rc\* sin
commit con huella estable por etapa, cache por huella y proof firmado de working-tree.
Inno LifecycleRoot/LifecycleId usa otra raiz/AppId y no instala accesos ni abre GUI.
Helper temporal reducido no recorta el runtime completo instalado.

Gates: PG0 1019 aprobadas/111 omitidas/13 advertencias; Ruff/pip check; Architect
production success/57 archivos/443.04 kB. ACL reales aceptan OWNER RIGHTS y rechazan
Everyone; Python/pythonw reales propios cierran y comandos ajenos no. Cadena firmada
sintetica rc13->rc14->rc15 con dos fallos/reintentos conserva datos/vault/TLS. SQL portable
real instala0012, rechaza passwords por rol, crea/limpia dos restores, conserva
bootstrap/raiz/sellado y detiene postmaster por pg_ctl.

Inno completo aun en curso. Dos primeros ensayos compilaron tres EXE pero timeout300s
fue insuficiente; logs registran instalacion completada despues. No cuentan como gate
aprobado. Nuevo ensayo usa raiz corta, presupuesto900s y reutiliza solo runtime
verificado en los paquetes sinteticos, rehaciendo inventario completo y ancla por ZIP.
Entregable final pendiente; actas previas preservadas y excepciones no renovadas.

## 46. Detalle Legible De Auditoria (2026-12-03)

Ampliacion solicitada por el titular: aplicar al modulo de Auditoria la presentacion legible
del acta45, especialmente al consultar el detalle. Solo proyecciones GET, presentacion
Angular, pruebas y esta acta; no reutilizar autorizaciones de operacion/publicacion.

**Correcciones:** GET /audit-events conservaba snapshots crudos y omitia actor_service_id y
actor_kind. Ahora entrega ambos y nombres aditivos para actores humanos/de servicio,
recursos de tipos conocidos y referencias anidadas singulares/plurales. audit_labels exige
admin y comparte exclusivamente la copia/resolucion recursiva con history_labels; conserva
los scopes y consultas del historial de tareas. Las consultas administrativas seleccionan
solo ID/nombre o columnas de lectura autorizadas, acotadas a referencias de la pagina.
Tipos de entidad por lista explicita, nunca SQL/modelos seleccionados por el payload.
No se interpreta owner_id polimorfico como usuario. Comentarios solo consultan su revision
vigente no anulada. Sin escrituras, add/flush/commit, permisos ni endpoints nuevos.

**Presentacion:** los 35 eventos del vocabulario vigente tienen traduccion, comprobada
contra las revisiones por AST. Tabla agrega Actor y traduce evento/entidad/resultado.
Detalle distingue Persona/Cuenta de servicio/Sin identificar, presenta estados anterior y
posterior por campos, nombres y listas, y coloca todos los bloques de soporte al final.
UUID/enums/codigos/campos modificados originales aparecen solo en soporte identificado;
permanecen intactos en estado, rutas y comandos. Codigos futuros muestran ausencia explicita
de traduccion, nunca Sin clasificar en auditoria. Se conservan cero/false, fechas, escape
de contenido y exclusion de campos secretos. Consultar/cerrar detalle no escribe ni agrega
GET /audit-events/{id}; la paginacion/cursor y el contrato de solo lectura se conservan.

**Limites de nombres:** un nombre capturado en el snapshot no se sustituye. En ausencia de
nombre historico se consulta el actualmente autorizado, sin afirmar que era el del evento.
Tipos desconocidos, referencias malformadas, comentarios anulados o nombres no disponibles
no se resuelven inventando identidades; la vista muestra ausencia y conserva soporte.

**Evidencia local:** 18 pruebas de etiquetas/rutas/alcance/inmutabilidad aprobadas; PG0
completo 981 aprobadas/109 omitidas/13 advertencias, OCOTE_RUN_PG_TESTS=0 y sin PGPASSWORD.
Ruff backend desktop packaging y pip check aprobados. Angular focal 141/141 y completo
283/283 ChromeHeadless; Architect production success=true/57 archivos/443.04 kB iniciales,
typecheck y presupuestos intactos. Pruebas DOM cubren actores humanos/de servicio/anonimos,
consulta y cierre reales, snapshots congelados, referencias y orden de soporte.
47 funciones de rutas no afectadas comparadas por AST sin cambios; escritor de auditoria,
migraciones, scripts, logos, locks, desktop y packaging intactos frente a HEAD.
Revision visual sintetica del bundle final en 1280/360 CSS: nombres sin UUID/codigos en
contenido principal, sin desbordamiento de pagina/solapamientos, cuatro columnas de datos
en escritorio y una en movil; tabla con desplazamiento interno en movil y logos cargados.
Vista previa loopback64855 bloqueaba API real; pagina/interceptores/servidor propios cerrados.

Acta45 y anteriores preservadas. No SQL/PG1/init-dev/BD real, instalacion/piloto/EXE,
build-desktop, keygen/custodia, commit o push. PG0/consultas compiladas y visual sintetico
no acreditan PostgreSQL real, datos del cliente, despliegue o homologacion productiva.
Siguiente paso: revision del titular; integrar/entregar requiere su decision explicita.

## 45. Legibilidad De Historial, Modulos Y Transiciones (2026-12-03)

Autorizacion del titular: auditar/refactorizar presentacion de estas tres superficies,
conservar IDs/enums/payloads y snapshots persistidos, validar offline y presentar informe
antes de cualquier commit. No reutilizar autorizaciones operativas ni cambiar migraciones,
scripts, logos, locks, instaladores, claves, configuracion o perfil instalado.

**Hallazgos y correcciones:** el historial solo resolvia al actor del evento; los snapshots
mostraban referencias sin nombres y las listas/anidaciones no diferenciaban nombres de IDs.
Faltaban traducciones de assignment_changed, subtask_due_date_changed,
subtask_schedule_changed y evidence_added. Ahora los 17 eventos oficiales tienen encabezado
espanol; Antes/Despues presentan campos etiquetados y referencias singulares/plurales,
con informacion legible antes de bloques de soporte explicitamente rotulados. Se conservan
fechas civiles, instantes, cero/false, escape de contenido y exclusion de secretos.

history_labels en read_labels agrega nombres a copias recursivas de lectura, nunca a
TaskHistory ni a sus before_data/after_data originales. Usuarios conservan readers_query;
tareas/objetivos/planes conservan scope y colaboradores solo obtienen contexto de sus tareas.
Subtareas/evidencias/comentarios/impedimentos/solicitudes quedan ligados a la misma tarea;
comentarios solo usan su revision vigente no anulada. Campos/opciones/etiquetas/plantillas
conservan alcance departamental/organizacional. Repeticiones y ejecuciones se ligan por
ocurrencias de la tarea; cuentas de servicio por su historial. Consultas acotadas a los IDs
de la pagina, sin escrituras/flush/commit ni endpoints/permisos nuevos.

**Limite historico:** se respeta un nombre ya capturado en el snapshot. Si solo existe el ID,
se consulta el nombre actualmente autorizado; esto no demuestra el nombre que tenia al
ocurrir el evento. Ausencia, referencia malformada o nombre no autorizado muestran ausencia
explicita, nunca una identidad inventada ni un UUID como nombre. Los IDs originales siguen
disponibles para estado, enlaces y comandos; soporte identifica por separado evento,
solicitud, tarea/subtarea, actor humano/servicio y codigo de evento.

**Modulos:** catalogo de presentacion completo para los 29 codigos de MODULES, sin usar
feeds como sustituto de calendar_feeds ni mostrar Sin clasificar. Nombres, categorias y
descripciones funcionales en Ejecucion, Colaboracion, Analisis y evaluacion, Comunicaciones,
Integraciones y Seguridad y administracion. Conserva No instalado/Sin configurar/Activo/
Inactivo, botones deshabilitados, expected_version y code al configurar. Un codigo futuro
desconocido muestra Modulo no reconocido; no se anuncia como instalado ni se activa.

**Transiciones:** GET de lista/detalle agrega from_stage_name/to_stage_name desde las etapas
referenciadas, incluidas inactivas. Tabla y detalle usan nombres; ausencia muestra Etapa no
disponible o Nombre no disponible en este registro. UUID, roles, is_active, versiones,
selecciones, validacion del grafo y comandos de creacion/edicion se conservan.

**Evidencia local:** 11 pruebas backend de etiquetas/rutas/alcance/inmutabilidad aprobadas;
PG0 completo 974 aprobadas/109 omitidas/13 advertencias, sin OCOTE_RUN_PG_TESTS=1 ni PGPASSWORD.
Ruff backend desktop packaging aprobado. Angular completo 280/280 ChromeHeadless;
Architect production success=true/57 archivos/443.04 kB iniciales, typecheck y presupuestos
intactos. Pruebas DOM cubren 29 modulos, 17 eventos, nombres anidados, soporte y payloads.
Revision visual sintetica del bundle production en 1280 y 360 CSS para modulos,
transiciones/detalle e historial: sin desbordamiento de pagina ni UUID referenciados en
contenido principal; historial dos columnas/escritorio y una/movil, tablas desplazables
dentro de su contenedor. Vista previa loopback8456 sin backend/interceptores cerrada.

Solo fuentes Angular, proyecciones/rutas GET backend, pruebas y esta acta cambian. Acta44
y anteriores se preservan. No SQL/PG1/init-dev/BD, instalacion/piloto/EXE/build-desktop,
keygen/custodia, commit o push. Gates sinteticos y consultas compiladas no acreditan
semantica PostgreSQL real, datos del cliente, homologacion productiva ni despliegue.
Siguiente paso: revision del informe por el titular; commit/entrega requieren su decision.

## 44. Build Desktop Fail-Closed Y Firma Del Instalador (2026-12-03)

Autorizacion puntual del titular: diagnosticar/corregir el build de feature/desktop-app,
crear un commit local sin push y generar v1.2.0-rc11. No ejecutar ni instalar el EXE,
operar el piloto/BD, generar claves o modificar la custodia existente. Base971ba9b incluye
25598aa y las correcciones TLS SKI/AKI, arranque, coordinacion de instancias y bytecode
del acta43. Las autorizaciones operativas historicas no se reutilizan.

**Causa:** el catalogo regenerable .sf estaba versionado y no excluido. Comparacion JSON
contra HEAD: solo writtenAt/generation cambiaron, no el contenido funcional. Sus refrescos
externos vuelven sucio el checkout aunque inicialmente este limpio. Ruff/pytest/pyc/Angular
ya tienen exclusiones; Architect escribe en dist ignorado y el payload/ISCC usan trabajo
externo. .gitignore ahora excluye /.sf/ y se retira solo el catalogo del indice, con permiso
explicito y comprobacion de bytes iguales en disco. No se revierte su contenido local.

**Controles:** git_clean conserva status porcelain/untracked=all con cwd ocoteApp y exige
HEAD estable. Comprueba Ruff, pip, pytest, Architect, package, sign, cache verificada,
payload, ISCC y promocion. El error/failed.json identifica la etapa; el error cuenta entradas
sin divulgar rutas o contenidos. No se acepta Git sucio por ser un archivo ignorado/versionado.
Los tres intentos previos 27f16a7b856d4303a317915e677ba54b,
588698369656454dae9c724819f8234c y cefabe575fa04d82a9d53defde757d79 contienen solo failed.json
con state=failed/promoted=false; su retirada autorizada no abarca otras entregas ni insumos.

**Firma/evidencia:** se conserva Ed25519 del ZIP. El EXE lleva firma desprendida
OCOTE-Setup.exe.sig de las mismas claves existentes, verificada antes de promover;
no es Authenticode ni concede confianza Windows. Vincula version/commit/tamano/SHA256
y build-proof.json. Este registra hashes del ZIP, inventarios/ancla del payload y fuentes
desktop comparadas con el checkout; cada pyc inventariado exige magic313 y flags3
(checked-hash), sin escribir caches en el piloto. EXE.sha256 se verifica contra los bytes
firmados. source.json y la evidencia de la entrega identifican el commit real del build.

**Gates:** Ruff backend desktop packaging, 178 pruebas desktop/packaging (4 advertencias),
pip check y diff aprobados. Pruebas rechazan cambios de EXE/huella/version/commit/firma/
ancla/evidencia; Inno compila plantilla real en temporal, nunca ejecuta el instalador.
Insumos verificados Python3.13.12/2076 archivos nativos/60 wheels/lock intacto;
inventario SHA256 d81997a4c48f13c5519d5824e032d1d84c93840a98bc8ca2b50e617b8060c17d.
El resultado del build real queda en OCOTE-Releases/v1.2.0-rc11/desktop y su evidencia
firmada, sin editar actas anteriores o renombrar rc10. Scripts/migraciones/logos/locks
intactos; no instalacion, PG1/SQL, keygen, push ni homologacion productiva por estos gates.

## 43. Auditoria Integral Y Perfilado De OCOTE Desktop (2026-12-02)

El titular autorizo auditoria/mejoras de la cadena pyw -> launcher -> bootstrap -> host -> delivery/PostgreSQL/Uvicorn -> payload, conservando acta42 y protegidos. Posteriormente autorizo explicitamente actividad tecnica inevitable de iniciar/cerrar PG propio y STOP IPC de la instancia activa solo tras verificar identidad; no DDL/DML, captura administrativa, migracion, instalador, keygen cliente o commit. Resultados fuera del perfil; configuracion/TLS/checkpoints JSON/DPAPI se compararon por SHA256 antes/despues. Esta autorizacion no se reutiliza como permiso general de operacion.

### Hallazgos Y Cambios

1. **I/O de inventario:** rglob + plain_path por archivo repetia sondeos de padres/.git y stat. scandir sin seguir enlaces obtiene metadata una vez por entrada; rechaza reparse points/junctions, Git anidado, archivos especiales, rutas inseguras, colisiones y archivos adicionales. SHA256 por bloques de1MiB permite cancelacion por bloque sin cambiar hashes. Comparacion inicial sobre7160 archivos: verify_bundle30481 ->11134ms, inventarios identicos. No se omite ningun archivo del inventario.
2. **Verificaciones repetidas:** activate_bundle, configure_installed y plan_transition hacian tres inventarios completos; ZIP/firma se repetian ante una copia identica de la clave publica durable. OpeningVerification reutiliza solo dentro del proceso/apertura con comprobacion de metadata del arbol y de entradas del artefacto; identidad publica distinta invalida. No se persiste cache ni se transmite como autoridad al host. El host verifica independientemente firma/ZIP y arbol completo antes de backend; VerifiedDistribution liga la recepcion al directorio y detecta cambios antes de evitar verify_directory/firma consecutivos en delivery. Entrada CLI independiente conserva verificacion completa; una huella suelta no es recepcion valida.
3. **ACL:** no habia una normalizacion DACL recursiva, sino repeticion de chequeos de padres durante el inventario. ensure_private comprueba la DACL existente y solo repara la ruta privada si no cumple; no reescribe ACL correctas ni padres/binarios. DPAPI/estado/TLS mantienen sus fronteras de validacion; las dos lecturas de bootstrap sellado y validaciones TLS independientes se conservan.
4. **UI/instancia:** pyw verifica la entrada minima del launcher antes de importar; inventario completo/firma/site se ejecutan tras reservar la instancia y mostrar splash. Preflight pesado va a un trabajador, con callbacks Tk en hilo UI para upgrade; atiende foco/STOP y cancelacion. STARTING/RUNNING secundarios enfocan y terminan sin dialogo de cierre; CLOSING/STOP_PENDING esperan con limite y reutilizan la ventana de espera al adquirir. Registro IPC atomico; un mutex existente cuyo IPC aun no se publico no se inventa como STOP_PENDING. Recepcion ready durante cierre se descarta; control_lock/stop_requested evita crear un host despues de cancelarlo. Pruebas de foco/error/STOP usan event loop simulado e hilos reales; no afirmar verificacion visual nativa de todos esos cruces.
5. **Sondeos Windows:** connect IPv4/IPv6 gastaba unos2s por puerto vacio. GetExtendedTcpTable de listeners IPv4/IPv6 evita conexiones; si la API falla, mantiene fallback acotado. La salud HTTPS con localhost intentaba IPv6 antes de servidor IPv4: conexion fija a127.0.0.1 mantiene SNI/hostname localhost, CA/CERT_REQUIRED, identidad y no redirects/proxy. Socket fallido se cierra; no cambia TLS remoto o PostgreSQL ni la compatibilidad TLS acotada del acta42.
6. **Cierre:** se conserva STOP privado -> Uvicorn2s/force_exit solo HTTP -> dispose -> pg_ctl fast/wait de PG propio verificado. Dispose final se conserva por el camino HTTP forzado; no se elimina una guarda de limpieza por ahorrar0-1ms. No force-kill de PG ni borrar PID. STOP_PENDING conserva el bloqueo y exige revision, no se considera cierre sano.
7. **Bytecode:** prepare_payload genera pyc CHECKED_HASH reproducible con dfile relativo estable, registra derived_bytecode en runtime-inventory y hashes en SBOM/offline-manifest/ancla. Se valida antes de site y el cliente conserva -B/PYTHONDONTWRITEBYTECODE: lee caches precompiladas, no escribe en arbol instalado. Precompilacion activada para payloads nuevos; --no-precompile-bytecode permite excluirla explicitamente. El ZIP/backend firmado sigue sin pyc: no se altera su contrato ni las revisiones. No se precompilo ni modifico el runtime instalado.

### Comparacion Real Antes Y Despues

Baseline exacto de esta evidencia:7e025ef1c52f53a9a12451f110f41edcf9ec66dc. Para repetir despues de otro commit, usar --baseline-ref con esa referencia; el perfilador la transmite a los dos interpretes. --stop-existing solo se utiliza con nueva autorizacion explicita de STOP cooperativo y tras comprobar identidad, nunca como permiso permanente.

[Perfilador reproducible](../packaging/desktop_profile.py): baseline HEAD de acta42 y codigo actual sobre los mismos archivos firmados/configuracion/CA/BD; launcher y host en interpretes nuevos separados. Solo salud, sin login humano, navegador ni instalador. Normalizacion del perfil sustituida por comprobaciones sin escritura durante el perfilado; logs Uvicorn no van al perfil. PG puede escribir archivos tecnicos por la autorizacion explicita. Baseline primero, optimizado despues: cache SO/antivirus/carga de maquina influyen; una pareja no es percentil ni SLA. Los tiempos de funciones son inclusivos y no deben sumarse con subtareas o etapas acumuladas.

| Etapa / medida en ms                                      |     Antes |                           Despues |
| --------------------------------------------------------- | --------: | --------------------------------: |
| Pipeline instrumentado hasta ready, sin GUI               |    135821 |                             30981 |
| Preflight launcher total                                  |    101015 |                             14726 |
| verify_bundle, total de llamadas                          | 93832 (3) |                          8633 (1) |
| ZIP/firma en preflight, total                             |  3743 (2) |                          2026 (1) |
| configure_installed, inclusivo                            |     42489 |                              2263 |
| plan_transition, inclusivo                                |     20003 |                              1064 |
| load_config por llamada                                   |         1 |                               0-1 |
| Host hasta ready                                          |     31879 |                             15364 |
| verify_release / arbol firmado                            |      5768 |                              1771 |
| Imports backend frios, perfilados separadamente           |     11419 |                             10104 |
| Estado, DPAPI inicial y sondeo hasta runtime-build, delta |      2250 |                               130 |
| read_bootstrap inicial                                    |       130 |                               119 |
| Sondeo HTTP libre                                         |      2018 |                                 3 |
| Runtime-build hasta HTTP_START, delta                     |      7386 |                              2039 |
| verify_directory consecutivo                              |      3508 | No repetido; recepcion comprobada |
| read_bootstrap de runtime_app                             |       106 |                               115 |
| runtime_app, inclusivo                                    |      2022 |                              1818 |
| ensure_started PG, inclusivo                              |      1227 |                              1004 |
| postgres --version                                        |       160 |                                68 |
| pg_ctl status                                             |       125 |                               113 |
| pg_ctl start                                              |       827 |                               697 |
| HTTP_START hasta READY, delta                             |      5056 |                              1099 |
| Validacion TLS local de readiness                         |       374 |                               502 |
| Handshake/liveness/readiness, inclusivo                   |      4474 |                               376 |
| STOP -> HTTP detenido                                     |       171 |                               144 |
| Pool final dispose                                        |         0 |                                 1 |
| PG stop verificado, total                                 |       238 |                               246 |

Reduccion del pipeline en este par:77.2%; host51.8%. Frente a acta42, host15364ms contra52441ms y preflight14726ms contra231880ms, pero las mediciones historicas no eran un doble clic completo ni se obtuvieron bajo la misma carga; no sumar ni vender esos cocientes como benchmark controlado. Una comparacion intermedia de un solo proceso dio60279 ->31456ms; se reemplazo como referencia por la de dos procesos para incluir imports del host en su frontera correcta. READY implica live/ready200 y coincidencia de instancia/manifiesto; no acredita tiempo de pintura o primera interaccion de Angular. Tk, foco visual nativo, creacion de ventana Chromium y render/login humanos quedan para piloto UI separado; no se fabrican milisegundos de etapas no ejecutadas.

Evidencia temporal privada: ocote-desktop-profile-t1l8ouoh/results.json, ramas before/after y logs; comparacion intermedia en ocote-desktop-profile-x8v1f_hr. Ambas ramas retornaron0, emitieron ready y dejaron HTTP libre; hashes de config/TLS/checkpoints iguales. No snapshot integral de filas ni prueba de recuperacion off-host por estas consultas de salud. Origen conocido/sellado no se migro ni inicializo; no se reabrieron fases cerradas.

### Evaluacion Real De Bytecode

Dos copias temporales de site-packages del runtime aprobado, app.main del backend firmado, tres interpretes nuevos -I/-S/-B por modo. Fuentes:9537/7496/8123ms, mediana8123; CHECKED_HASH:2579/2359/2397ms, mediana2397, reduccion70.5%. Inventario de copias24944ms/5072 archivos frente24915ms/8431; variabilidad/caches impiden afirmar coste nulo por archivo extra. Compilacion de3359 caches74701ms solo en build; contenido e inventario deterministas entre rutas distintas comprobados. Evidencia ocote-bytecode-evaluation-ok4x8fr2/evaluation.json; copias source/compiled retiradas tras medir, JSON conservado. Esta ganancia no se suma al pipeline30981ms: el piloto instalado no tiene las caches nuevas.

### Gates Y Limites

Ruff backend desktop packaging, pytest desktop/packaging168 aprobadas/4 advertencias/32.42s, pip check y git diff --check aprobados. Payload sintetico fisico con bytecode/inventarios/imports comprobados y plantilla real compilada con ISCC7; EXE temporal no ejecutado. Regresiones STARTING/RUNNING silenciosos, espera/cancelacion de cierre, foco/STOP en preflight, recepcion invalida/cambios, firma/site, TCP nativo/fallback, SNI/hostname, ACL sin reescritura y bytecode reproducible; PG de tests con dobles, mediciones reales separadas. Scripts/, revisiones0001-0012, logos y ambos locks intactos; sin commit/keygen cliente/EXE instalado ni cambios de configuracion/TLS/negocio. Nuevos cambios necesitan entrega coherente; no reutilizar EXE/cache anterior. Persisten imports backend de~10s y variacion de inventario por SO/antivirus; no se desactiva antivirus ni se omiten firmas para acelerar. Cruces GUI/instalador reales, fallo de alimentacion/host bloqueado y latencia percentil siguen sin homologacion por estos gates.

## 42. Reapertura TLS Python313 Y Readiness Diagnosticable (2026-12-02)

El titular reporto instalacion/configuracion correctas y timeout al reabrir tras llegar al login. Cierre anterior completo: HTTP2303ms/pool1ms/PG2206ms; AuthlibDeprecationWarning/WinError10054/CancelledError de cierre no prueban fallo de BD. Causa de reapertura confirmada offline: Python3.13 activa VERIFY_X509_STRICT y los certificados desktop legados no tienen AKI del servidor/SKI de CA. OpenSSL verify -x509_strict devuelve errores85/86; Uvicorn arrancaba, pero el host ocultaba el rechazo TLS y agotaba120s sin emitir ready. No era huella de manifiesto distinta: ambos lados usan el mismo JSON canonico.

Nueva generacion agrega SKI/AKI en CA/servidor y KeyUsage del servidor; prueba handshake real en loopback efimero con contexto por defecto estricto, no solo load_cert_chain. No rota certificados existentes ni instala confianza. El titular autorizo explicitamente compatibilidad local acotada: solo perfil LOCALAPPDATA/OCOTE/desktop-installation/tls con rutas ca.crt/server.crt/server.key exactas, ACL/archivos reales, CA autoemitida y servidor firmado, vigencia/clave/SAN/EKU validos y formato legado exacto OCOTE CA UUID/RSA3072/SHA256/extensiones/criticidad. Solo ese contexto retira VERIFY_X509_STRICT; mantiene CERT_REQUIRED, check_hostname, CA explicita y firma/identidad del runtime. Nuevos certificados, rutas personalizadas, remoto y PostgreSQL conservan validacion estricta; no CERT_NONE ni cambios globales. Firma/hostname/formato incorrectos bloquean; no fallback tras rechazar un certificado.

Host registra etapas APP_MANIFEST/RUNTIME_IMPORTS/STATE_CLASSIFICATION/RUNTIME_BUILD/HTTP_START/TLS_VERIFY/HEALTH_READY/READY con elapsed_ms; contexto TLS reutilizado y TLS_LEGACY_LOCAL explicito. Clasifica TLS, autorizacion HTTP, respuesta e identidad: errores permanentes notifican/cierra HTTP y launcher rechaza sin esperar salida/120s; conexion/503 transitorios reintentan dentro del limite. Logs solo codigos/tiempos permitidos, sin token/credenciales/errores crudos. STOP/pool/PG propio siguen cooperativos, sin force-kill ni borrar PID. Prueba de cierre mide desde STOP y no incluye imports en frio; limite3s intacto.

Diagnostico real autorizado: preflight inventario/firma/sellado aprobado; primer host con TLS estricto detenido tras rechazo, codigo0/HTTP libre/sin SQL. Segundo ensayo usa host corregido del checkout con Python/backend/ZIP instalados, sin ejecutar instalador ni modificar fuentes instaladas. Contexto local legado conserva CERT_REQUIRED/hostname; emitio ready en52441ms, live200/ready200/instancia-manifiesto correctos. Solo consultas de salud con identidad runtime y secretos en memoria, sin captura administrativa/PG1/DDL/DML/migracion. Cierre HTTP187ms/pool1ms/PG567ms, retorno0/HTTP libre. Hashes de desktop-config/TLS/checkpoints JSON/DPAPI iguales antes/despues; logs y actividad tecnica de arranque/cierre permitidos, no afirmar snapshot integral de filas por esta comprobacion.

Rendimiento pendiente: preflight del segundo diagnostico231880ms e imports/runtime-build de host47024ms antes de HTTP. Es medicion de diagnostico, no tiempo exacto de UI ni homologacion de arranque rapido; no se omitio inventario/firma para acelerar. Gates151 pruebas desktop/packaging/4 advertencias/54.48s, Ruff backend desktop packaging/pip check/diff aprobados; ISCC compilo plantilla real con payload temporal y EXE no ejecutado. Scripts/migraciones0001-0012/logos/locks intactos, sin commit/keygen cliente/nuevo EXE productivo/rotacion TLS ni cambio de excepciones. El icono instalado aun usa codigo anterior: necesita nueva entrega coherente; no reutilizar/renombrar el EXE previo. Causa TLS corregida y comprobada en host real, lentitud de inventario/imports aun pendiente de optimizacion autorizada sin debilitar integridad.

## 41. Payload Desktop Completo Y Compilacion ISCC Real (2026-12-02)

El titular reporto helper faltante en PrepareToInstall de rc7 y autorizo correccion/compilacion real sin instalar EXE. Causa comprobada en prepare_payload: lista fija solo bootstrap/launcher/runtime_host/pyw, omitiendo managed_update e installer_maintenance. Builder ahora exige esos seis modulos y copia todos los .py/.pyw de la raiz desktop; todos quedan en offline-manifest/ancla. Packaging delega al mismo builder, sin otra lista de copias. No scripts/, revisiones0001-0012, logos ni locks modificados.

Inno bloquea compilacion si faltan helper/managed_update y extrae explicitamente python/desktop/delivery hacia temporal desde el instalador nuevo antes de copiar app. PrepareToInstall nunca usa helper de una version previa; desinstalacion usa el helper que el payload completo deja en app/desktop. Firma/autoridad/anti-downgrade, STOP privado, PG propio con pg_ctl fast15s y respaldo/conservacion de datos siguen como acta40, sin fuerza ni limpieza de state real.

Prueba del builder genera un payload fisico con pip/motores simulados, comprueba los seis archivos y dependencias locales por AST y cobertura de inventario. Compila la plantilla real con ISCC7 disponible, DesktopVersion/OfflinePayload/salida temporal y comprueba returncode0/OCOTE-Setup.exe; guarda log de compilacion fuera del checkout y no ejecuta el EXE. Casos rc5/rc6 sin helper nuevo y sin archivos nuevos en app: preflight usa helper temporal, STOP previo en caso activo simulado, desinstaladores legados simulados y limpieza permitida sin depender del binario anterior. No prueba de instalacion real o extraccion ejecutando el EXE en perfil cliente.

Gates: Ruff backend desktop packaging aprobado; desktop/packaging132 aprobadas/4 advertencias/50.69s, incluidas compilacion real y dos escenarios de compatibilidad preflight; git diff --check aprobado. ISCC compilo un instalador de prueba, no un release comercial firmado ni un EXE instalado. No keygen/commit/PG1/SQL/servicios/datos del piloto modificados; rc7 ya construido sigue historico. Generar otra version coherente y repetir piloto autorizado antes de homologar; no reutilizar cache/payload/EXE antiguos ni renovar excepciones.

## 40. ACL De Datos E Instalador Unico Desktop (2026-12-02)

El titular autorizo corregir reapertura repetida con ACL Windows normales y reemplazar instaladores paralelos por uno unico, sin scripts/, revisiones0001-0012, logos ni locks. No EXE instalado/compilado, keygen, commit o operacion del estado real por estas validaciones. Esta autorizacion permite reparar ACL de datos privados identificados; sustituye la prohibicion anterior de repararlas en esas rutas, no autoriza cambiar padres, binarios o carpetas ajenas.

**Frontera de privacidad:** OCOTE y Programs/OCOTE Desktop se comprueban solo como directorios reales sin enlaces/junctions/Git, nunca se exige ni aplica su DACL privada. normalize_profile opera idempotentemente solo desktop/launcher.log, desktop-installation/state/tls/app y desktop-config; DACL del usuario actual por Win32 SetNamedSecurityInfoW compatible con windows_private_acl, sin cambiar propietario ni rebajar verificacion. Atomic JSON protege el temporal antes de escribir y reemplaza el archivo sin exigir ACL especial al padre. Launcher y bootstrap usan la misma operacion; bytecode deshabilitado en pyw/launcher/bootstrap/host/helper y entorno de hijos. Fallos incluyen DESKTOP_UNAVAILABLE:STAGE:ERROR_CODE, incluido error del host; no valores secretos o excepciones crudas.

**Reapertura:** sellado saludable conserva residuos/logs y acepta installing solo si coincide instancia/solicitud/head del intento completo; DPAPI se verifica en el host. Checkpoint ajeno/fallo/mantenimiento siguen bloqueados. Setup que solo tiene prepared/paired/log tecnico se respalda antes de crear otro, sin PGDATA. Triple apertura usa base/log y binarios en ruta fija creados por mkdir/write_text/copytree normales; compara icacls de padre/binarios antes/despues sin cambios. Runtime frio llama host.run, verify_release/verify_directory/windows_private_acl/read_bootstrap reales; HTTP/SQL/PG siguen simulados, no piloto acreditado por el test.

**Instalador unico:** AppId OCOTE.Desktop, ruta LOCALAPPDATA/Programs/OCOTE Desktop y solo OCOTE en Escritorio/Menu Inicio. PrepareToInstall extrae Python/desktop/ZIP firmado a temporal y ejecuta installer_maintenance; fuente temporal al principio de Files para no descomprimir todo antes. Conserva/verifica autoridad/version previas antes de parar, STOP por IPC autenticado al launcher y comprobacion nativa de procesos gestionados. Si queda PG propio, verifica PID/instante/imagen/PGDATA/puerto y ejecuta pg_ctl fast/wait/t15, usando binario existente o soporte firmado temporal sin cambiar la identidad esperada. Python/PG no verificable o persistente bloquea sin taskkill/F ni borrado de PID. Informe temporal sanitizado indica codigo/proceso bloqueador a Inno.

Despues de parar y comprobar, ejecuta unins anteriores con VERYSILENT/SUPPRESSMSGBOXES/NORESTART. Directorios legados 1.2.0-_ solo se retiran tras comprobar ausencia de enlaces/PG_VERSION; datos inesperados bloquean antes de desinstalar. Limpia accesos OCOTE 1.2.0-_ y grupos de version en Known Folders, conserva OCOTE actual. InitializeUninstall/CurUninstallStepChanged usan el mismo cierre antes de borrar binarios; mutex impide nuevos arranques durante cambios. Los desinstaladores ya publicados no adquieren los hooks retroactivamente; el nuevo preparador para antes de invocarlos.

**Opciones:** default actualizar conservando datos/configuracion, o limpia desde cero con respaldo privado desktop-clean-backup-UUID de desktop-installation/config/desktop, nunca release-signing. No elimina datos ni claves para empezar: referencias/DPAPI del respaldo requieren recuperacion aprobada, no abrirlo como otra instalacion. Al conservar, el registro durable mantiene version anterior aunque el nuevo paquete reemplace la misma ruta; primer arranque ejecuta protocolo upgrade/restore cifrado/reopen antes de confirmar rutas, o abre igual artefacto en reparacion. Firma distinta/downgrade/estado inconcluso siguen bloqueados. Modo limpio no permite saltar autoridad/anti-downgrade previos.

**Gates:**130 pruebas desktop/packaging aprobadas/4 advertencias/42.15s, Ruff backend desktop packaging y diff aprobados. Native Windows ACL/DPAPI/icacls sin padres privados en fixture, triple arranque, STOP IPC, pg_ctl15s existente/temporal, bloqueo sin fuerza, eliminacion de accesos/version legada con uninstaller doble y respaldo/conservacion de custodia. Inno revisado estaticamente/sintaxis de extraccion contrastada con documentacion oficial; no compilado ni instalado. No PG1/SQL real/servicios/certificados de cliente modificados. Requiere version nueva, firma y piloto de Inno/WMI/procesos/recuperacion reales, sin renovar excepciones ni permisos administrativos.

## 39. Reapertura Sellada Y Diagnostico De Arranque (2026-12-02)

El titular reporto segunda apertura rc5 fallida antes del host tras instalacion/cierre correctos. Diagnostico autorizado estrictamente readonly con -B/PYTHONDONTWRITEBYTECODE: configuracion valida/rutas presentes; cero pyc o **pycache** en bundle/app; inventario, ACL del bundle/app y TLS aprobados. El bootstrap instalado fallo en STATE_CLASSIFICATION/CONFIGURE_INSTALLED con ValueError DESKTOP_RECOVERY_REQUIRED: installing.json permanece junto a sealed.json y ambos coinciden en instancia/solicitud, sin maintenance/local-failure. No se imprimieron secretos, leyeron datos PG ni modificaron archivos/ACL/servicios de LOCALAPPDATA/OCOTE.

**Clasificacion:** un sealed dict conserva logs/prepared/paired y acepta installing solo si state=installing corresponde al mismo state=sealed/instance/request_id/head-target no vacios. Checkpoint ajeno, fallo local, enlaces o mantenimiento siguen rechazados; no se borra installing.json. DPAPI/identidad se validan posteriormente por runtime como antes. El runtime de mantenimiento usa la misma clasificacion con permiso explicito y mantiene fencing de negocio. Setup previo solo prepared/paired validos y desktop-runtime.log, sin PGDATA/checkpoints/directorios adicionales: respaldo privado setup-reopen-UUID antes de crear otro Setup, nunca borrar datos/markers de instalacion real. TLS/config/estado se comprueban antes de mover el intento efimero; TLS faltante bloquea sin crear una carpeta nueva.

**Compatibilidad del mismo rc5:** el piloto no tiene desktop-binding ni application_version firmado (ambos posteriores). La nueva funcion acepta solo misma carpeta, mismo hash de manifiesto previamente preparado, recibo ready y arbol exacto, con firma contra la publica de config. No registra otra autoridad ni permite cambio de version/artefacto sin metadata firmada. Evaluacion de configure_installed corregido sobre ese mismo disco, con todas las escrituras bloqueadas, aprobo created=false y SEALED. Transiciones siguen los cercos y protocolo de acta38, no se usa la excepcion de reapertura como actualizador.

**Cadena y diagnostico:** pythonw fija dont_write_bytecode y PYTHONDONTWRITEBYTECODE antes de bootstrap; runtime_environment agrega la variable despues de retirar entorno heredado, con -B en comandos como antes. Segunda apertura local apunta a /login. Fallos pre-host reciben codigo de etapa no sensible: DESKTOP_UNAVAILABLE:RUNTIME_INVENTORY/APP_MANIFEST/STATE_CLASSIFICATION/TLS_VERIFY/CONFIG_INVALID, o codigo desktop especifico con etapa; no excepcion cruda ni contenido secreto en launcher.log.

**Validacion:**114 tests desktop aprobados/4 advertencias/11.43s; Ruff backend desktop packaging y diff aprobados. Prueba de integracion reutiliza bundle firmado sintetico, primero start con host simulado, Setup real sin SQL y sellado DPAPI nativo en temporal con installing/prepared/paired/log/PGDATA, STOP cooperativo y segunda configure/start hacia login. Conserva config/TLS/checkpoint/inventario y no genera bytecode en payload/app. Negativos de checkpoint ajeno y Setup con PGDATA permanecen cerrados; etapa no incluye texto de excepcion. No se instalo EXE, hizo commit o relanzo el piloto real; su codigo instalado no se parcheo. Requiere nueva entrega y piloto autorizado, sin reutilizar permisos administrativos ni renovar excepciones.

## 38. Revinculacion Y Actualizacion Gestionada De Desktop (2026-12-02)

El titular autorizo resolver reinstalacion/cambio de version de OCOTE Desktop sin perder estado ni debilitar firma. Cambios en bootstrap/launcher/runtime_host/managed_update, helper distribuible delivery_desktop, manifiesto de delivery/packaging e Inno; no scripts/, revisiones0001-0012, logos ni locks. No instalacion EXE, keygen, commit, SQL/PG1 o modificacion del piloto por estas validaciones.

**Autoridad y version:** solo carpetas gestionadas directas de LOCALAPPDATA/Programs/OCOTE Desktop/version. Remote y Python/rutas externas personalizadas no se sobrescriben. Configuracion gestionada exige state/TLS/artefacto/firmas y release por hash coherentes, sin enlaces/Git. desktop-installation/signing-public.pem y desktop-binding.json conservan ancla PEM/huella Ed25519, version semantica, bundle, hash de configuracion y artefacto fuera de los binarios desinstalables. Nuevos ZIP declaran application_version dentro del manifiesto firmado (package --application-version, aportado por packaging); debe coincidir semanticamente con la carpeta, no basta renombrarla. rc4<rc5<final, downgrade o cambio de ancla/PEM rechazados; igual version solo mismo artefacto para reparacion. Primer registro gestionado tambien exige version firmada.

**Intento sin instalar:** solo prepared.json/paired.json, sin carpetas adicionales, PGDATA, installing/sealed/maintenance/local-failure. Conserva desktop-config-before-UUID.json y mueve el estado efimero completo a setup-before-UUID, sin borrar marcadores o datos de negocio. Prepara/verifica el release del ZIP nuevo, conserva TLS/state_directory y escribe config atomica/registro de ancla. desktop-rebind.pending.json bloquea si falla la promocion; en exito queda state inexistente y Setup puede generar otro codigo nuevo. No autoempareja ni crea personas/defaults. Puerto ocupado bloquea, no conecta a un servidor antiguo.

**Sellado:** no revinculacion directa aunque Alembic head sea igual; el contrato de release requiere upgrade/restore/recibo/reopen del artefacto nuevo. Tk solicita operador y passwords runtime/migrador ocultas, solo en memoria y stdin privado, no CLI/config/logs. Host verifica release y DPAPI/origen del sellado existente; observa/levanta solo cluster propio, ejecuta delivery_upgrade.upgrade con respaldo cifrado/restore UUID aislado/no-op/preservacion y deja complete.json. Inicia runtime nuevo cercado por maintenance, verifica reopen con UUID/CA/healthTLS/ancla/recibo y lo cierra cooperativamente. Solo despues se confirma config atomica si reopen.json corresponde a misma instancia/artefacto y no queda maintenance. Fallo conserva referencia exacta de evidencia/pending y bloqueo, no elimina estado ni regenera claves. No se ejecutaron estos pasos contra cliente real; delegacion probada con dobles.

**Instalador:** InitializeSetup/InitializeUninstall y pre-copy consultan WMI por procesos python/pythonw/postgres en carpetas gestionadas; desconocido/error bloquea con aviso espanol, nunca fuerza cierre. Mutex de instalador bloquea launcher durante cambios; se libera al terminar copia/registro para permitir inicio de pantalla final. AppId y accesos directos separados por version para que desinstalar una obsoleta no retire registro/accesos de otra. No UninstallDelete sobre OCOTE/state/TLS/evidencias. Los desinstaladores ya publicados no se parchean retroactivamente; usar cierre aprobado antes de ejecutarlos y los nuevos accesos versionados.

**Validacion:** Ruff backend/desktop/packaging aprobado; desktop+packaging119/119 PG0/4 advertencias/11.23s y diff aprobados. Casos rc4->rc5 efimero/sellado con y sin carpeta previa, respaldo/config/TLS/PGDATA/instancia, protocolo obligatorio/recibo, downgrade/firmante distinto/rutas corruptas/PGDATA/checkpoints, paquete renombrado y Remote/custom conservados. Helper incluido en ZIP y probado sin SQL. Configuraciones Ruff desktop/packaging extienden politica backend E/F/I/UP/B existente para evitar reglas ajenas heredadas del repo padre. Inno revisado estaticamente, no compilado/instalado; WMI, GUI, restore/reopen y migracion real aun requieren piloto separado.

**Limites de adopcion:** una instalacion antigua sin desktop-binding puede adoptar la publica aun presente en su config; si esa carpeta ya fue borrada y no hay copia durable de la ancla, SIGNER_ANCHOR_MISSING bloquea y requiere recuperacion por canal aprobado. No inferir confianza de la publica del paquete nuevo. Paquetes antiguos sin application_version firmado no sirven como target gestionado nuevo: generar otra version coherente, no reetiquetar ZIP. No renovacion de permisos administrativos/excepciones por estos gates.

## 37. Cierre HTTP Acotado Y Diagnostico Por Etapa (2026-12-02)

El titular reporto STOP_PENDING al cerrar el piloto rc4 y autorizo acelerar HTTP/cierre propio, sin EXE/commit ni forzar PostgreSQL. Uvicorn Config del host y tools.delivery especifican timeout_graceful_shutdown=2/timeout_keep_alive=2 para Setup y Runtime. STOP/EOF marca should_exit inmediatamente; watchdog espera como maximo2s la salida HTTP y, si sigue vivo, activa solo server.force_exit. No termina el proceso PostgreSQL ni cambia sus datos/PID.

El host libera explicitamente el engine asociado a session_factory del runtime activo despues de salir HTTP, incluso si force_exit omite el lifespan normal. Disposal es idempotente si el lifespan ya limpio el pool. PG propio se intenta cerrar en finally aunque falle el pool; identidad PID/instante/directorio/puerto/imagen estricta y pg_ctl -D DATA -m fast -w -t10 stop. Record inexistente o PID ausente no generan espera/arranque. Un fallo de identidad/pool/PG conserva diagnostico y no emite cierre complete ni exito ficticio.

Eventos privados registran http_stop_ms/db_dispose_ms/pg_stop_ms y etapa del timeout, sin credenciales. Launcher drena el reader antes de cerrar el log, solicita STOP antes de esperar al navegador, espera host hasta30s sin kill y registra etapa pendiente. Splash se difiere500ms: cierre completo rapido evita parpadeo; navegador/host pendientes mantienen progreso/reintento y estados CLOSING/STOP_PENDING. Salida limpia no tiene espera minima ni se interpreta como permiso de borrar estado.

Validacion: desktop96 aprobadas/4 advertencias/8.40s; Ruff configurado desktop/tools.delivery y git diff --check aprobados. Regresion con reloj real y servidor simulado esperando keep-alive exige force_exit/salida<3s, orden HTTP->dispose->PG y ausencia de STOP_PENDING. Negativo de pool confirma intento PG y fallo preservado; PID ausente omite stop; logs solo incluyen metricas permitidas. No se repitio Edge/Chrome/HTTP/TLS/PG real del piloto ni PG1/SQL, no servicios/PID/state alterados. Actas previas intactas; nueva entrega firmada y piloto posterior necesarios para acreditar tiempos reales.

## 36. Validacion Y Recuperacion Del Formulario Setup (2026-12-02)

El titular reporto422 durante instalacion del piloto rc4: la SPA borraba los valores y ocultaba el formulario. Correccion en feature/desktop-app, sin EXE/commit ni protegidos. Estas pruebas son locales; no se repitio instalacion cliente, SQL/PG1 ni manipulacion del estado del piloto.

**Auditoria:** esquemas Connection/PortableLocal/Install/LocalInstall y UserCreate, servicios installation/portable_postgres y bootstrap_admin. Texto normal se recorta exteriormente; ExactSecret conserva espacios. Administrador: password12..128, sin composicion adicional durante bootstrap, distinta de SQL; nombre1..120, correo<=254 con patron usuario@dominio.con-punto sin espacios/otro@ y canonicalizacion minusculas, motivo10..2000. Local: tres passwords distintas14..128,3 de4 clases Unicode minuscula/mayuscula/digito/no-alfanumerico, sin U0000..001F ni U007F; carpeta1..500 sin controles inferiores a32, descendiente nuevo del estado privado comprobado por servidor. Puerto entero1..65535. Externo: host1..253/patron ASCII letras-digitos-punto-guion-colon y no IP literal, IP aprobada valida/no unspecified/multicast, passwords runtime/migrador1..1024 y distintas, verify-full/CA publica no vacia<=65536 sin PRIVATE KEY. Base/roles fijos ocoteAppDatabase/ocote_runtime/ocote_migrador; primer admin activo sin departamento; zona IANA disponible, confirmacion humana y test_id valido/preservado siguen obligatorios.

**Angular:** validadores de longitudes por puntos Unicode y recorte equivalente, correo sin limites extra de local-part, composicion Unicode portable (incluidos digitos no decimales derivados de Python), IP/host/CA/puerto/ruta y relaciones entre passwords. Campos fijos readonly. Ayuda visible bajo cada control, errores seguros al tocar/intentar avanzar, estado de error para validaciones de grupo; subscript Material dinamico para evitar superposicion de textos. Datos PostgreSQL se conservan en memoria tras Probar, igual que los valores400/422; no storage/logs ni envio de espacios recortados en passwords. Zonas y revision se reciben por metadata autenticada status/pair; no revision0011 hardcodeada ni zona elegida por viaje. Chequeos de certificado, red, permisos y ruta absoluta permanecen en servidor, no se prometen por validacion del navegador.

**Errores:** handler RequestValidationError solo de Setup devuelve field_errors con path/rule permitidos y maximo32 entradas, sin input/msg/context/secretos.400/422 mantienen formulario, valores y aprobacion, resumen seguro y controles rechazados/tocados; vuelve al paso corregible y permite editar sin perder datos. No se afirma que cualquier400/422 pruebe ausencia de escrituras.503/500/fallo fatal y codigos de instalacion sellada/en curso/recuperacion siguen bloqueados; capability vencida vuelve a emparejamiento y no redirige a login. Guards/CSRF/Web Locks/roles/SSL/Secure y serializacion/checkpoints del servidor conservados. Corregir un campo elimina su error backend; no retry automatico de instalaciones.

**Validacion:**19 pruebas Setup Angular,45 backend installation, suite Angular completa264/264 ChromeHeadless; PG0889 aprobadas/109 omitidas/13 advertencias/56.05s y Ruff backend aprobados. Casos nuevos:400/422 conservados, formulario422 renderizado/errores por campo, limites min/max/Unicode/espacios/confirmacion/credenciales independientes, hostname/IP/CA, zona del servidor y503 bloqueado. Dos pruebas backend verifican422 sin filtrar passwords ni crear installing y metadata IANA. Karma conserva avisos configuration404 de dobles y un aviso OutputRef destruido, sin fallos de la suite; no prueba del piloto real. Scripts/, revisiones0001-0012, logos, package-lock y requirements.lock sin cambios. Se necesita paquete nuevo firmado con backend/SPA coherentes y posterior piloto autorizado; no actualizar el rc4 instalado editando el checkout ni borrar state para probar.

## 35. Herramientas De Empaquetado Versionadas (2026-12-02)

Tras borrado accidental de OCOTE-Releases, el titular autorizo packaging/ como fuente en Git, sin modificar scripts/, revisiones0001-0012, logos o locks. Tres wrappers Bash, ocote_release_tools.py, fuente ocote_web_bootstrap.py y README; ningun binario/wheel/llave en esa carpeta. OCOTE-Releases queda para insumos/trabajo externo/entregables, no unica copia de scripts. [Uso vigente](../packaging/README.md).

prepare-offline-inputs.sh ejecutado: copia limpia de Python3.13.12 x64/Tcl-Tk8.6.15,60 wheels exactas por hashes del lock, licencias originales/inventario ocote-python313-tk-v1/huellas/marca piloto. Destino offline-inputs/python31312, inventario SHA256 d81997a4c48f13c5519d5824e032d1d84c93840a98bc8ca2b50e617b8060c17d. Rutas de sonda normalizadas para no depender del UUID de staging. --force o ruta limpia exigidos si existe; preparacion/promocion atomica y respaldo previo, sin borrar insumos ajenos ni adoptar Python como redistribucion homologada.

build-web/build-desktop exigen Git limpio en ocoteApp, claves existentes de la custodia y version nueva, nunca keygen/commit/tag/push. ZIP cacheado debe coincidir con commit/ancla y target313; firma verificada antes de usarlo. Web genera CMD con publica vigente incrustada y wrapper de compatibilidad, seis archivos con huellas en version/web. Bootstrap conserva instalar/plantillas/actualizar/reabrir, estado/TLS/perfil/versiones y mantenimiento/restore/recibo, sin SQL ni servicios ejecutados en esta validacion. Desktop valida insumos/piloto -rc\*/Inno7/Spanish, usa prepare_payload y DesktopVersion/OfflinePayload, genera EXE/huella en version/desktop solo al invocarlo autorizadamente.

Seis pruebas focales aprobadas de render/ancla incorrecta/version/llaves ausentes/Git sucio/inputs existentes, sin claves privadas persistidas ni builds reales. Ruff packaging/sintaxis Bash aprobados. No build Angular, firma de entrega, compilacion/instalacion EXE, keygen, PG1/SQL, servicios, commits o renovacion de excepciones. Falta revision/commit por el titular para disponer de Git limpio antes de construir y posterior piloto/redistribucion; reconstruccion de insumos no homologa cliente.

## 34. Correcciones De Ciclo De Vida Y Setup Del Piloto Desktop (2026-12-01)

El titular reporto cuatro fallos del piloto real v1.2.0-rc3 y autorizo corregir codigo en feature/desktop-app, sin EXE/commits ni archivos protegidos. Estas correcciones se validaron localmente; no se repitio el piloto instalado ni se alteraron sus procesos, state, PostgreSQL, certificados o secretos. Las actas33 y anteriores conservan evidencia historica; los nuevos resultados no renuevan permisos administrativos ni excepciones.

**Cierre y puerto:** el launcher deja de usar la vida del PID inicial de Chromium como vida de la ventana. Cada apertura usa un perfil privado exclusivo; EnumWindows obtiene el PID de la ventana y verifica ejecutable/argv del proceso con APIs nativas y el user-data-dir exacto. La ventana puede seguir viva aunque salga el padre. Cierre normal WM_CLOSE solo de ventanas verificadas, STOP por stdin privado al host/Uvicorn should_exit y finally de OwnedPostgres con PID/instante/directorio/puerto/imagen verificados y pg_ctl fast/wait. Sin terminate/kill de PG, taskkill /F ni borrado de PID. Cualquier puerto HTTP ocupado, IPv4 o IPv6, bloquea en launcher y host; ya no se adopta un servidor previo ni se abre el navegador contra el. Identidad nativa probada con Python benigno temporal, HTTP/PG de cierre con dobles; no Edge/Chrome/PG del piloto certificado por esos tests.

**Dialogo y renovacion:** Toplevel Tk no modal, Entry readonly seleccionable, Copiar codigo/confirmacion Copiado, vigencia15min/hora de expiracion y Generar nuevo codigo. El dialogo no bloquea el poll de cierre; cierre idempotente para reintentos. RENEW_SETUP via stdin privado llama Setup.renew_pairing bajo RLock no bloqueante. Solo prepared/paired sin installing/sealed/local-failure/maintenance y sin cierre; valida identidad/origen, persiste prepared atomico con generacion/hash no secreto/expiracion y sincroniza memoria. Invalida codigo anterior, sesion emparejada y prueba de conexion; no auto-renueva TTL ni borra state. Fallo de persistencia invalida capacidades y exige recuperacion; renovacion ocupada/checkpoint se rechaza. Autorizar y ejecutar pair/tests/install se serializan para no usar una autorizacion vieja despues de renovar. Evento de sellado deshabilita renovacion en desktop; no endpoint publico que emita codigos.

**Frontend Setup:** /api/v1/setup-mode solo informa setup/runtime, sin codigo ni credenciales; Runtime se confirma por dispatch activo, no solo Setup.closed. Guard de login/rutas autenticadas consulta modo antes de auth, interceptor bloquea Runtime/SSO incluso NO_SESSION cuando modo Setup. Modo no comprobable falla cerrado hacia instalacion. SETUP_CAPABILITY_INVALID conserva /instalacion, borra capacidades/prueba y vuelve al emparejamiento con mensaje de renovacion. Se elimina el enlace a login durante bloqueo de Setup; SETUP_SEALED solo redirige tras confirmar Runtime, y exito exige respuesta sealed. Otros fallos tras intentar instalar siguen bloqueados para evitar reenvio irreversible. Roles/CSRF/Web Locks/SSL/Secure, esquema0001-0012 y locks/dependencias conservados.

**Gates:** desktop92 aprobadas; desktop+installation135 aprobadas; PG0 completo881 aprobadas/109 omitidas/13 advertencias/83.10s; Ruff backend y desktop aprobados. Angular focal32, F4 114 y suite completa257/257 ChromeHeadless aprobados. Cuatro fallos iniciales de dobles F4 por contrato nuevo de modo corregidos sin relajar RBAC; Karma conserva avisos404 de configuration en esos dobles, no fallos de la suite ni prueba del servidor del piloto. Tests nuevos cubren padre del navegador salido/ventana propia, argv nativo/otro perfil rechazado, puerto ocupado/race/IPv6, STOP HTTP antes de PG propio, clipboard, renovacion vencida/estado irreversible/busy/fallo de persistencia y guards/SSO/Setup sin login indebido.

**Limites y siguiente paso:** no compilar EXE, commit, PG1/SQL real, manipulacion de state/PID o servicios por este arreglo. scripts/, revisiones0001-0012, logos, package-lock y pins intactos. ocote_desktop.pyw sigue delegando a main y su finally cooperativo; el seguimiento/cierre se corrigio en launcher/host. Se necesita version nueva con backend, SPA y desktop correspondientes, ZIP firmado y autorizacion posterior de recompilacion/piloto. rc3 instalado no se actualiza con editar el checkout; no reutilizar su ZIP antiguo ni borrar state para retomar. Reapertura de un intento preinstalacion cerrado sigue requiriendo recuperacion aprobada; la renovacion implementada opera en el servidor activo antes de instalar.

### Estado Vigente Y Como Leer Las Actas (2026-12-01)

Para saber que hacer hoy, empezar por [acta33](#33-migracion-controlada-a-python31312-2026-12-01), [entrega17](05-paquetizacion-instalacion-y-actualizaciones.md#17-entrega-vigente-con-python31312-2026-12-01) y [entorno vigente](04-entorno-y-portabilidad.md#entorno-operativo-vigente-python31312-2026-12-01). Las actas conservan el resultado de cada fecha: un pendiente antiguo no reabre una fase ya cerrada ni convierte su permiso administrativo en vigente. No se reescriben hashes, conteos ni evidencias de F1-F12/F7.

| Superficie                           | Situacion vigente documentada                                                                                                                                                             |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Runtime                              | Python3.13.12 x64/Tcl-Tk8.6.15,60 versiones conservadas y lock Windows313 con hashes; compilador pip-tools aislado con pip25.3.                                                           |
| Mejoras de escritorio y presentacion | Puntos1/2/3/4 y ayuda de formularios implementados; no pendientes de reprogramacion general.                                                                                              |
| Componentes offline                  | 60 wheels/runtime limpio/licencias/inventarios en offline-inputs/python31312, separados de312; preparados para piloto, no redistribucion homologada.                                      |
| Entrega Web                          | Generador actual entrega cinco archivos en version/web; ocote-web-instalar.cmd verifica firma/target antes de extraer. release.sh y ocote-cliente.cmd maestros delegan al flujo nuevo.    |
| Entrega desktop                      | Generador prepara/compila a version/desktop; requiere ZIP313 nuevo e insumos aprobados. No nuevo EXE acreditado por esta alineacion.                                                      |
| Codigo y origen                      | Head de codigo0012/doce revisiones; ultimo origen documentado0011/72 tablas/12 releases terminales, sin medicion ni apply nuevos.                                                         |
| Gates mas recientes                  | Acta33: PG0863 aprobadas/109 omitidas/13 advertencias,82 desktop incluidas/Ruff/pip aprobados. Angular252/Architect aprobados en acta32 anterior; no repetidos por docs.                  |
| Lo que falta                         | Aprobar redistribucion/riesgos, ZIP firmado313/EXE, ensayo real0012/actualizacion/paso de cliente312 a313, piloto limpio y recuperacion/proveedores/custodia/supervisor/capacidad reales. |

Esta alineacion es documental: no build, firma, instalacion, PG1/SQL, administracion, servicios, nuevos permisos ni renovacion de excepciones. El [manual](../MANUAL-MAESTRO-OCOTE.md) explica esos pasos por tipo de usuario; no es una autorizacion para ejecutarlos.

## 33. Migracion Controlada A Python3.13.12 (2026-12-01)

**Runtime operativo migrado en feature/desktop-app por autorizacion explicita del titular.** Fase1 sin cambios del repo: Git limpio, CPython corporativo3.13.12 x64 localizado, Tk8.6.15 funcional y60 wheels binarias de los pins existentes verificadas contra hashes oficiales PyPI/no yanked. Instalacion temporal estricta e imports xmlsec/psycopg/lxml/cryptography/pydantic-core/Pillow/argon2/SQLAlchemy/SAML/LDAP/Authlib aprobados, sin SQL.

Fase2: pyproject exige >=3.13,<3.14 y Ruff py313; .venv recreada con3.13.12, entorno312 preservado fuera del repo. Lock regenerado con --generate-hashes y60 pins originales identicos, hashes Windows/cp313, instalado offline con --require-hashes/--only-binary. No se agregaron ni actualizaron dependencias. pip-tools7.5.2 usa una API retirada en pip26.3: compilacion realizada en venv temporal3.13.12 con pip25.3 de ensurepip, sin alterar el pin pip26.3 del proyecto ni parchear site-packages. Regeneraciones futuras requieren ese compilador aislado y restricciones de los pins anteriores; el lock Windows no acredita wheels Linux/nube.

La unica correccion funcional313 es OWNER RIGHTS de mkdir(mode=0o700) en Windows: GetNamedSecurityInfoW obtiene propietario real y DACL; S-1-3-4 solo se admite si el propietario coincide con el SID actual. Administradores/SYSTEM conservados; propietario distinto/acceso Everyone siguen rechazados. Prueba nativa positiva/negativa y suites de ACL/cifrado/aislamiento aprobadas; helpers historicos sin cambios. Builder desktop exige inventario ocote-python313-tk-v1/python313.dll/parche exacto3.13.12, sonda exacta y ZIP que declare31312; Inno cerca DLL313. Cuatro negativos de target, fixture firmado313 y82 desktop aprobados. Revisiones0001-0012 y cabeza0012 conservadas.

Fase3 externa: OCOTE-Releases/ocote_release_tools.py, bootstrap Web y cuatro shells migrados; originales/hashes conservados en migration-python313-20261201/original-scripts. release.sh y ocote-cliente.cmd delegan al flujo Web verificado, no al instalador legacy que extraia antes de comprobar firma. Insumos nuevos en offline-inputs/python31312:60 wheels, runtime corporativo limpio3.13.12/Tcl-Tk8.6.15, licencias reales e inventario SHA256 b41e30f64fa27a7f734dc5040e6175d047255cac3a69499649ac8a3ca16de471. from-local-python/pilot_only=true/production_approved=false, no homologacion de redistribucion. Insumos312 y v1.2.0-rc2 intactos; rechazo del rc2 firmado antes de extraccion y SHA original verificados. CMD maestro regenerado3.13/CRLF con bootstrap y ancla publica aprobada; no ejecutado.

Fase4: Python3.13.12, pip check sin conflictos, Ruff backend limpio, PG0 completo863 aprobadas/109 omitidas/13 advertencias/67.29s; sintaxis de prepare-offline-inputs.sh/build-web.sh/build-desktop.sh/release.sh aprobada. Runtime copiado/Tk/imports nativos/pip check y60 wheels revalidados. Referencias312 de actas anteriores son historicas; pycparser==3.12 es version de biblioteca y no se cambia. No powershell.exe, commits, instaladores, EXE, servicios, PG1/SQL/conexiones al origen ni lectura de database/data; scripts/ y helpers/migraciones/logos/package-lock preservados. No renovacion de excepciones. Falta un ZIP nuevo firmado313 y autorizacion posterior de compilacion/piloto/operacion; rc2 no se renombra ni reetiqueta como313.

## 32. Presentacion En Espanol Y Nombres Legibles (2026-12-01)

**Punto4 implementado y validado localmente en feature/desktop-app.** El titular autorizo presentacion Angular en espanol y nombres principales en lugar de referencias tecnicas; ampliacion backend solo cuando falta un nombre, estrictamente aditiva en lecturas ya autorizadas. No se reabren negocio, instalacion o migraciones; FormNoteComponent/FieldHelpComponent y los contratos de los incrementos anteriores se conservan.

**Cobertura:** Salud y custodia traduce proveedores/configuracion/resultados/propositos y muestra titular; Institucional traduce modulos/colores/alcances/almacenamiento externo; Integraciones traduce proveedores/permisos/eventos/opciones/estados y presenta nombres de conectores, usuarios y suscripciones; Colaboracion presenta titulos de dependencias/resumen del comentario padre/severidades; Evidencias e Historial muestran nombres de actores autorizados y eventos; Importaciones traduce errores/columnas y describe lotes por entidad/filas; Operaciones avanzadas usa Restauracion y acciones en espanol; Detalles agrupa IDs en trazabilidad secundaria y Busqueda traduce tipos y alcances. UUID/codigos siguen presentes en estado, enlaces, valores de seleccion, comandos y soporte, nunca se reemplazan por nombres para mutar. Los errores desconocidos usan mensajes neutros, no detalles crudos de servidor.

**Backend aditivo:** read_labels resuelve solo IDs de las filas ya autorizadas. Dependencias aplican el mismo scope de tareas; actores se limitan a lectores permitidos del recurso; comentario padre se consulta dentro del mismo recurso y no expone texto si fue anulado. Titulares y asociaciones de Integraciones se enriquecen despues de las comprobaciones administrativas/modulos existentes, sin nuevo endpoint, tabla, migracion o directorio publico de usuarios. Campos previos/paginacion/UUID se preservan y las mutaciones no usan estas etiquetas. Un nombre no disponible o no permitido sigue ausente y la UI lo indica sin inventarlo. No son nombres historicos reconstruidos ni se reescriben hechos guardados.

**Verificacion:** Angular completo252 aprobadas/0 fallidas ChromeHeadless, incluidas regresiones de traduccion, UUIDs conservados, soporte secundario y errores saneados. Architect ocoteApp:build:production success=true con typecheck y presupuestos intactos; recibo temporal del resultado, sin depender de un CLI que no termine. PG0 completo854 aprobadas/109 PG omitidas/13 advertencias/93.87s; seis pruebas de etiquetas acotadas/aditivas/sin escrituras y Ruff backend aprobados. Comparacion AST contra Git confirma54 manejadores POST/PUT/PATCH/DELETE intactos en routers afectados. Markdown/anclas/diff se validan al cierre. No SQL, PG1, lectura de database/data, GUI real, nueva captura administrativa, reinicio de servicios o acceso al origen por estos resultados.

**Preservacion:** revisiones0001-0012, package-lock/requirements.lock, scripts/logos/helpers historicos y archivos de instalador/CMD sin cambios de esta pasada; cambios previos del titular conservados. No ZIP/EXE nuevo, firma/publicacion/commit/tag/push ni renovacion de excepciones. El empaquetado offline del Punto3 sigue pendiente de runtime limpio/licencias/huella, wheelhouse aprobado y ZIP firmado nuevo que incluya los cambios autorizados; no reutilizar ni renombrar artefactos anteriores. PG0 no acredita homologacion PostgreSQL/host cliente ni motor externo real.

## 31. Bootstrap E Instalador Desktop Offline (2026-12-01)

**Punto3 implementado en feature/desktop-app y validado con PG0; EXE nuevo pendiente de insumos.** El titular cerro Puntos1/2 y autorizo exclusivamente instalador offline/bootstrap/primer arranque. [Contrato16](05-paquetizacion-instalacion-y-actualizaciones.md#16-instalador-desktop-autosuficiente-y-offline-2026-12-01)/[operacion y build](../desktop/README.md). Punto4 de textos en ingles/IDs sigue sin cambios; no PG1/origen ni actualizacion del canal web/servidor.

**Entrega de codigo:** desktop/bootstrap.py verifica arbol Python/desktop/delivery contra inventario anclado, Ed25519 y ZIP antes de habilitar site o extraer/importar la aplicacion; rechaza rutas peligrosas, enlaces, colisiones y builds/versiones incompletos. Version privada por hash de manifest, recibo y comparacion exacta al reutilizar, no overwrite de intentos fallidos. TLS Win32 privado con CA y servidor distintos, SANlocalhost/loopback, vigencia/cadena/llave comprobadas; CA privada no se persiste y no hay rotacion silenciosa. Instalacion de ca.crt solo en ROOT/CurrentUser tras consentimiento expreso; nunca LocalMachine ni bypass. Genera nueve rutas y desktop-config.json atomico; configuracion avanzada sigue disponible y una previa se conserva.

**Primer arranque:** host desktop consume el mismo create_setup_app/RuntimeDispatch del ZIP aprobado, sin invocar setup CLI ni ocote-cliente.cmd. Solo estado inexistente construye Setup y prepara las evidencias del UUID real mediante Punto1. Codigo temporal via pipe privado/dialogo local, nunca URL/log; no autoempareja ni inventa administrador/password/zona. Confirmacion humana instala/sella y el dispatch cambia al runtime sin reemplazar ventana. Sellado valida DPAPI/identidad; parcial, checkpoint, fallo local o mantenimiento bloquean antes de probar puertos/iniciar servicios, sin regenerar secretos. Cierre/propiedad PG/instancia unica de Punto2 conservados.

**Build offline:** prepare_payload requiere runtime CPython3.12 x64 completo/Tcl/Tk limpio, inventario exacto con huella aprobada independiente/licencias, wheelhouse compatible completo por hashes del lock y ZIP firmado nuevo con Setup.prepare_evidence. No acepta una venv, un embeddable sin Tk ni dependencias heredadas del desarrollador. Copia/comprueba runtime, instala wheels solo --no-index/--require-hashes/--only-binary, comprueba pins/licencias/parche Python/Tcl/imports/pip y emite inventario/SBOM CycloneDX1.6 con textos legales y archivos nativos. Inno usa Spanish.isl y pythonw incluido con -I -S -B; no consulta registro Python ni copia/ejecuta CMD. La procedencia/firma del EXE sigue siendo raiz externa: la huella auto-incluida no la sustituye.

**Gates:** test_evidence/test_f7/test_installation/test_delivery/test_desktop_launcher:208 aprobadas/9 PG omitidas/5 advertencias/82.97s, incluidas74 desktop; Angular setup.spec y platform.page.spec20/20 ChromeHeadless. Ruff backend/desktop y pip check aprobados;25 focales adicionales aprobadas tras exigir parche Python exacto. Build offline completo usa Python/wheel ficticios y subprocesos simulados; criptografia, TLS, DACL y archivos solo en temporales. No instalar CA real, ejecutar GUI/Setup cliente/servicios ni SQL por esos tests. No build Angular productivo/PG1 ni homologacion host limpio.

**Insumos y preservacion:** Python3.12.0/Tk existen en el host del desarrollador pero no son un runtime redistribuible aprobado; faltan runtime portable limpio/inventario/licencias/huella y wheelhouse cerrado. Se requiere reconstruir/firmar un ZIP que incluya Puntos1/2, no renombrar rc1 ni reutilizar su manifest. Inno Setup7 y Spanish.isl estan disponibles fuera de PATH. No nuevo OCOTE-Setup.exe, instalacion o publicacion; artefactos anteriores conservados. Sin conexiones/lectura de database/data, administracion/capturas/reinicios/PowerShell; tools.delivery, web/servidor, CMD externo, revisiones0001-0012, locks/helpers/scripts/logos preservados. Estado BD no medido ni modificado; evidencias historicas no se reescriben y excepciones no se renuevan.

## 30. Evidencias Privadas Y Cierre Visible (2026-12-01)

**Puntos1 y2 implementados en feature/desktop-app; validacion focal, no homologacion real.** [Contrato15](05-paquetizacion-instalacion-y-actualizaciones.md#15-evidencias-privadas-y-cierre-visible-2026-12-01)/[uso desktop](../desktop/README.md#evidencias-privadas-por-instancia). Esta autorizacion amplia backend/Angular solo para preparar evidencias y prellenar su ruta; no reabre F1-F12 ni cambia las decisiones del resto de proveedores.

**Punto1:** ruta calculada con Known Folder del usuario Windows que ejecuta el backend: LOCALAPPDATA/OCOTE/instances/UUID/evidence, con quarantine y objects. Setup nuevo prepara antes de sellar; Guardar local_storage tambien prepara la ruta elegida. CreateDirectoryW recibe DACL protegida exclusiva del usuario desde la creacion; private_root valida despues. Repetir conserva archivos; no se ajustan ACL existentes, no se aceptan enlaces ni arboles Git. Metadata administrativa default_local_storage_root solo calcula, sin crear carpetas por GET; Angular la propone unicamente cuando no hay ruta explicita. Guardar no prueba ni activa; cambiar root con evidencias conserva EVIDENCE_STORAGE_MIGRATION_REQUIRED antes de crear otro destino. No se crea un proveedor ni configuracion de negocio durante el setup.

**Punto2:** estados STARTING/RUNNING/CLOSING/STOPPED/STOP_PENDING; cerrar por X vuelve a mostrar splash, progreso indeterminado y mensaje Cerrando OCOTE y deteniendo servicios... El IPC autenticado informa el estado de toda la aplicacion, incluido un navegador pendiente. Segunda apertura espera visualmente hasta12s con intercambios acotados, sin lanzar otro runtime; solo enfoca si recibe RUNNING confirmado. Cancelar espera al hilo de adquisicion antes de liberar coordinacion. STOP_PENDING conserva ventana/mutex y permite reintento explicito; STOPPED solo tras confirmar cierre. No se fuerza navegador/runtime/PG. La propiedad PG se captura tanto desde ensure_started como desde PortablePostgres.prepare, incluso si falla despues del arranque; stop exige PID, instante de inicio, directorio, puerto e imagen iguales y usa solamente pg_ctl fast/wait. No se detienen servicios preexistentes ni se retiran PID.

**Gates:** los cuatro slices solicitados test_evidence/test_f7/test_installation/test_desktop_launcher:113 aprobadas/9 PG omitidas/4 advertencias de dependencias/8.53s, incluidas43 desktop. Angular platform.page.spec11/11 ChromeHeadless; Ruff backend y desktop con reglas del backend/pip check aprobados. Directorios y DACL Win32 se comprobaron en temporales privados; SQL, PostgreSQL, procesos, IPC y ventanas se cubren con dobles. No ejecucion de GUI real, PG1, setup real ni build/paquete nuevo por estos resultados.

**Preservacion y siguiente paso:** sin conexiones al origen, lectura de database/data, arranques/reinicios de servicios, capturas administrativas ni PowerShell. No se modifica CMD/instalador, revisiones0001-0012, scripts/logos/helpers historicos o locks; no commit/tag/push/publicacion. No se vuelve a medir el estado de la BD. Punto3 queda aprobado solo como direccion futura: instalador100% offline/autocontenido con Python3.12/Tk, dependencias aprobadas verificadas por hash, licencias/SBOM y Spanish.isl, sin Python previo ni Internet en cliente. Su implementacion requiere otra autorizacion. Punto4 no recibe cambios generales de textos/UUID.

## 29. Escritorio Windows Aditivo (2026-11-30)

**Implementado y validado con procesos/ventanas/red simulados; no homologacion desktop ni EXE compilado.** [Guia completa](../desktop/README.md)/[contrato14](05-paquetizacion-instalacion-y-actualizaciones.md#14-canal-de-escritorio-windows-2026-11-30). El titular autorizo codigo aislado desktop/, una prueba nueva bajo backend/tests y documentacion, manteniendo web/in-house sin cambios. No PG1/SQL/origen/database/data/PowerShell, no dependencias nuevas ni servicios/ventanas reales.

**Entregado:** ocote_desktop.pyw y launcher.py con configuracion HTTPS Local/Remote por usuario, splash/dialogos Tk, deteccion Edge/Chrome, App Mode/perfil separado, mutex/IPC para instancia unica y foco. Local requiere paquete firmado extraido y estado sellado/TLS ya preparados; autentica servicio existente por live200/ready autenticado/instancia/manifest o inicia host propio oculto. Host verifica firma/arbol antes de imports, reutiliza tools.delivery y oculta sus utilidades nativas. Cierre cooperativo de Uvicorn por STOP/EOF; PG solo si ensure_started lo inicio y PID/-D/puerto/imagen coinciden, pg_ctl fast/wait sin force-kill ni retirar PID. Runtime/cluster preexistentes y Remote nunca se detienen por cerrar desktop.

**Instalador:** icono ICO generado en desktop/assets leyendo logo oficial intacto; prepare_payload autentica el mismo ZIP del canal web antes de extraerlo para plantilla Inno Setup. La plantilla consume payload/ZIP/SIG/publica/CMD y crea accesos OCOTE en Escritorio/Menu Inicio a pythonw, sin cmd/PowerShell, y configuracion opcional. Requiere Python3.12/Tk y preparacion Local previos; no incluye Python/wheels ni ejecuta setup oculto ni migra. ISCC no esta instalado aqui, por lo que OCOTE-Setup.exe no se compilo ni se presenta como artefacto cliente. PWA omitida para conservar src/index/build intactos. Firma del ZIP no firma el shell/EXE: procedencia/firma del instalador y piloto Windows quedan pendientes.

**Gates:** slice desktop25 aprobadas; PG0 completo791 aprobadas/109 omitidas/13 advertencias/110.16s; Angular239/239 ChromeHeadless; Architect production success/56 archivos/434.15kB iniciales; Ruff backend y desktop con reglas del backend/pip check aprobados. Markdown/enlaces/diff/protegidos se verifican al cerrar. Tests cubren configuracion, salud HTTPS exacta, puerto ajeno/reutilizado, firma/tampering, instancia secundaria, stop cooperativo, PG propio/reutilizado/cambio de PID y ocultacion de hijos sin ejecutar ninguno real. No prueba de reboot/corte de energia ni garantia absoluta anti-PID residual por esos mocks.

**Preservacion:** backend/app/src/API/migraciones0001-0012/tools.delivery/scripts/logos/helpers/locks sin cambios en este incremento. La web consume el mismo bundle y no conoce una variante desktop. Futuras actualizaciones requieren build/paquete/firma/deploy aprobados; no lectura dinamica de Git ni migracion desde el icono. No commit/tag/push o publicacion en esta tarea. Ultimo estado BD conocido no se vuelve a medir ni se promociona por este cierre.

## 28. Validacion De Archivos Y Revision0012 (2026-11-30)

**Implementacion completa en codigo y gates offline aprobados;0012 no aplicada, sin homologacion real.** El titular autorizo revision aditiva posterior a0011 y adaptacion del artefacto/actualizador, sin reabrir F1-F12. [Contrato13](05-paquetizacion-instalacion-y-actualizaciones.md#13-validacion-de-archivos-y-revision0012-2026-11-30) gobierna.0001-0011/scripts/logos/helpers f1-f12/lockfiles inmutables, sin dependencias nuevas. No se conecto a ocoteAppDatabase ni se leyo database/data; sin PG1/captura administrativa/PowerShell/servicios/motores reales/publicacion GitHub.

**Entregado:** selector Windows Defender recomendado en Windows/ClamAV/Solo validacion estructural en Salud y custodia > Proveedores. Configuraciones cerradas: Defender timeout1..120 y ruta obtenida del SO; ClamAV conserva port/timeout y protocolo; estructural sin configuracion de comandos/rutas. Guardar/probar/activar con version, prueba vigente y unico activo. StructuralOnly exige password actual/motivo/checkbox de riesgo; reautenticacion existente/bloqueo/auditoria persistida, aceptacion en configuration_revisions y audit_events sin secretos. Evidencias/logos/imports comparten selector; metadata diferencia antimalware de formato, salud avisa desactivacion auditada y no hay fallback ante error/timeout/binario ausente/amenaza.

**Revision20261130_0012:** amplia CHECKs heredados de proveedores sin perder sus condiciones previas; conserva ClamAV y conectores existentes; private_assets/evidence_files/import_jobs admiten marcas veraces, scan_engine admite los tres modos. Indices unicos aseguran un validador activo y una configuracion por tipo nuevo. No crea datos de negocio, no backfill de historia, downgrade bloqueado con recuperacion/fix-forward aprobado. Plan Alembic0011->0012 de una revision y0012->0012 vacio probado sin SQL; prueba PostgreSQL de preservacion/no-op preparada y omitida por falta de autorizacion, no acreditada realmente.

**Entrega:** head de codigo0012/doce revisiones y matriz0011->0012/0012->0012. Mantenimiento/quietud/locks/backup cifrado/restore autenticado del archivo cifrado permanecen bloqueantes. Target migra primero en destino aislado y se comprueba no-op/preservacion; origen migra despues, compara filas/catalogo/ACL/seguridad/boveda/raiz y segundo upgrade identico. Backup conserva fuente real en contexto/recibo, target0012 se acredita por separado antes de reopen. Guardas de salud/operacion/workers actualizadas; helpers originales no cambian. Compatibilidad validada con dobles PG0, no restore ni migracion reales.

**Gates registrados:** PG0 completo766 aprobadas/109 omitidas/13 advertencias/53.02s; slice nuevo21 aprobadas/1 PG omitida; slice backend entrega/imports150 aprobadas; Angular239/239 ChromeHeadless, slice evidencia/proveedores124/124, Architect production success/56 archivos/434.15kB iniciales; Ruff backend y pip check aprobados. Docs/enlaces/estructura/diff por comprobacion final. Pruebas cubren Defender limpio/amenaza/ausencia/error/timeout, formato disfrazado, riesgo obligatorio/auditoria, seleccion ambigua/no fallback, matriz/head y orden de restore/migracion/no-op simulado. No confundir motores simulados con certificacion Windows Defender/ClamAV ni SQLite con constraints PostgreSQL.

**v1.2.0 y wrappers externos:** inspeccion estatica acotada de release.sh/ocote-cliente.cmd: no referencias rigidas0011/once migraciones/ClamAV ni PowerShell detectadas. Release usa --postgres-dir; cliente invoca setup/upgrade/reopen y --pg-bin. No cambian banderas del CLI ni se requiere instalar ClamAV si se elige Defender. Construir paquete nuevo completo/firmado con0012, nombre/version v1.2.0, recibos nuevos preservados; no renombrar v1.1.0, reutilizar su manifest ni automatizar aceptacion de riesgo. Wrappers no modificados/ejecutados; su instalacion real/piloto/semantica completa quedan por verificar. No commit/tag/push o publicacion de release en esta tarea.

## 27. PostgreSQL Portable Local Integrado (2026-11-27)

**Implementado y validado localmente con procesos/conexiones simulados; ensayo real portable pendiente.** [Contrato rector12](05-paquetizacion-instalacion-y-actualizaciones.md#12-postgresql-portable-integrado-2026-11-27). Incremento de instalacion separado, sin nuevas migraciones ni reapertura funcional F1-F12/F7. Empaquetado --postgres-dir opt-in con minimos bin/lib/share, rechazo de datos vivos/enlaces/backups/logs/exports/locks, manifiesto SHA256/firma Ed25519 y componentes file del SBOM por contenido. Sin bandera conserva paquete sin PostgreSQL.

Wizard Local muestra puerto/carpeta privada/tres passwords independientes fuertes y base ocoteAppDatabase readonly; Nube conserva host/IP/roles/CA/verify-full. local-checks solo comprueba precondiciones; local-install crea cluster18 nuevo UTF8/SCRAM/loopback, roles no privilegiados/base/btree_gist y reutiliza0011/no-op/admin explicito/DPAPI/RSA3072/sellado irreversible. Secretos fuera de argv/respuestas/estado plano; password postgres no queda en bootstrap. Fallo intenta parar solo su proceso por identidad Win32/-D/puerto, conserva estado y exige recuperacion, nunca borra PID ajeno ni reinicia datos. Runtime/workers inician o verifican solo cluster propio sellado antes de SQL; sin initdb/admin en arranque. Plantillas reflejan ese orden sin instalar tareas. Upgrade puede omitir --pg-bin solo desde arbol portable coincidente con manifest firmado.

**Gates:** PG0 744 aprobadas/108 omitidas/13 advertencias, Ruff backend/pip check aprobados; Angular233/233 ChromeHeadless, slice Wizard9/9 con selector/readonly Local-Nube/payloads/credenciales/puerto/admin, Architect production success/56 archivos/434.15kB iniciales. Backend incluye aprovisionamiento/cleanup/version/PID residual/arranque propio y negativos de paquete/CLI/firma/SBOM, todo simulado; no PG1/initdb/pg_ctl/SQL real. Evidencia bajo LOCALAPPDATA/OCOTE/portable-local/20a035d9-c732-4689-b93c-f750af27601a; baseline y verificaciones finales separadas, no se reescriben evidencias F7/Etapa2.

**Dry-run final:** PG0 repetido744/108 omitidas/13 advertencias/43.93s, JUnit pg0-final.xml. Evidencia dry-run-7c346ef8-f930-477f-aef8-1c8323dae31c/result.json: frontend real del Architect y runtime PostgreSQL totalmente ficticio, cero ejecuciones PostgreSQL; dos ZIP identicos por variante. Sin runtime180 archivos/SHA256 8d6fd9dc366f097c3a27749c36b4bf99c9c1bcfa49623ed64ea2090394a41538; portable188 archivos/SHA256 7b254277512e586b2b794b33b9f5a142b1555bc064ae499fb7e318ef464322ff,1034 componentes lock mas8 archivos nativos en SBOM. Firma/verificacion CLI Ed25519 reales con clave efimera externa; privada eliminada al finalizar. Este par no es firmante aprobado ni runtime proveedor ejecutable. Documentos finales/hashes de cierre separados del paquete ensayado; no se reescriben sus manifests o ZIP al registrar el resultado.

**Preservacion:** sin lectura de database/data ni conexion a ocoteAppDatabase/capturas administrativas/PowerShell/arranques o reinicios5432-8000-8443. Ultimo inventario BD real sigue siendo el historico0011/72/12; no medicion nueva ni salud200 actual atribuible a mocks. Se detectaron1583 rutas previas de database/postgres rastreadas y una regla comentada; autorizacion visible adicional para retirarlas solo del indice consumida, archivos en disco preservados y regla reactivada. Cero rutas PostgreSQL/data rastreadas;53 de54 hashes protegidos iniciales intactos, unica diferencia .gitignore, sin commit. Scripts/logos/0001-0011/helpers/locks intactos; ninguna dependencia nueva.

**Pendiente de promocion:** nueva autorizacion para ensayo Local portable real en host limpio/aislado, procedencia/version exacta/licencias y dependencias del runtime proveedor, identidad/custodia/firma real, conectividad externa y operacion/off-host. No es homologacion por mocks ni permiso para conectar al origen. Auditorias/excepciones Etapa2 conservan sus limites y vencimiento2026-12-24, sin remediacion o renovacion silenciosa.

## 26. Etapa2 Release Engineering (2026-11-27)

**Etapa2 implementada y validada localmente, sin despliegue/SQL; seguridad pendiente de decision de riesgo, no remediada automaticamente.** El titular autorizo firma Ed25519/SBOM/auditoria actualizada/reopen/plantillas Windows despues del cierre F1-F12/F7. Prohibio PG1/capturas/conexiones administrativas/origen/reinicios15972-8000-8443/PowerShell y cambios a scripts/logos/0001-0011/helpers f1-f12/locks; esas restricciones se respetaron. No se reabre el alcance funcional ni se ejecutan nuevos DDL. Evidencia privada **LOCALAPPDATA/OCOTE/release-engineering/e2776d22-9f7f-44bb-af62-d4749ef47a2d**; huella de codigo/config/tests **e9f86d9d8ac15baec7bcfde29c17b31c3c34f2c0151f0fa568e2d95bb801c89c**, nueve documentos por hashes separados.

**Firma y SBOM entregados:** delivery_security genera pares Ed25519 solo fuera del Git root/directorio nuevo/ACL privada, no imprime privados ni sobrescribe; sign crea envoltura separada con fingerprint publico/SHA ZIP exacto/manifest canonico, verify-signature exige --public-key/--signature y rechaza ZIP/manifiesto/firma/clave alterados. El proceso de esta etapa solo genero claves de prueba efimeras, sin identidad real de emisor. Setup/runtime/upgrade CLI requieren firma+ancla explicita y el arbol extraido debe corresponder al manifest firmado, no basta checksum adjunto. SBOM obligatorio **sbom.cdx.json/CycloneDX1.6**, **1034 componentes unicos (60 Python/974 npm)**, versiones exactas/purl/hashes SHA disponibles e integridad SRI; incluye dependencias build/dev y todas las plataformas presentes en locks, no afirma que todas corran en servidor. Sin UUID/fecha aleatoria en SBOM, mismos inputs producen mismos bytes/ZIP/firma. package-lock se incluye como inventario, nunca node_modules; Python lock y licencias preservados. Validacion de estructura del perfil generado/determinismo/correlacion con locks en tests, no certificacion externa del esquema completo CycloneDX.

| Auditoria consultada2026-11-27T17:22:53Z                       | Criticas | Altas | Moderadas | Bajas | Alcance                                                                        |
| -------------------------------------------------------------- | -------- | ----- | --------- | ----- | ------------------------------------------------------------------------------ |
| npm audit --json --package-lock-only --ignore-scripts, sin fix | 0        | 0     | 21        | 0     | 21 paquetes afectados segun npm, igual al registro historico                   |
| OSV, avisos unicos por alias sobre60 pins Python               | 0        | 0     | 1         | 1     | 2 avisos en1 componente: setuptools80.9.0;0 desconocidos tras normalizar alias |

Fuentes/respuestas originales/lock hashes y fecha en audit/npm-audit.json, python-osv-querybatch.json y python-osv-advisories.json; audit-normalized-summary.json documenta normalizacion sin segunda consulta y sin cambiar registros originales. Python: **GHSA-h35f-9h28-mq5c/CVE-2026-59890/PYSEC-2026-3447** son el mismo aviso moderado (colision Unicode MANIFEST.in en macOS); **GHSA-xmj3-9gf7-h52w** es un aviso bajo de escape de ruta Windows durante instalacion legacy wheel. Una dependencia Python afectada por maxima severidad moderada no son dos paquetes ni tres vulnerabilidades: se registran2 avisos unicos/3 registros de origen. Pins fijos reportan83.0.0/84.1.0 como versiones corregidas a evaluar, no resolucion de compatibilidad garantizada. Npm propone cambios mayores de build-angular22.3.0 y hasta downgrade CLI16.2.16 para ciertos metavisos; **no aplicar ciegamente --fix/--force/downgrade**. Requiere autorizacion separada para resolver compatibilidad/cambiar package.json/package-lock o build pin setuptools/requirements.lock y repetir gates apropiados. Ningun lockfile o dependencia se cambio/instalo en esta etapa.

**Excepciones y promocion:** la fecha documental **2026-12-24** no se renueva por emitir este reporte; las excepciones historicas eran locales, no autorizacion de cliente/datos reales/produccion. Angular18/61 alertas de antecedentes no son la auditoria actual de Angular21; tampoco21 moderadas significa auditoria limpia. Responsable debe remediar con nueva autorizacion o aceptar formalmente riesgo acotado y vencimiento antes del piloto segun exposicion; no se registra aceptacion ficticia. F1-F12/F7 siguen cerrados como evidencia tecnica, no ocultan riesgos de supply chain nuevos o pendientes.

**Reapertura y operacion entregadas:** upgrade futuro conserva instancia/request_id/release/marker digest y recibo complete.json **HMAC-SHA256** con raiz de instancia. Reopen verifica firma del paquete/ancla independiente, bootstrap DPAPI de instancia esperada/origen, recibo authenticated verified_pending_reopening/head/backup restaurado desde cifrado, marker exacto y salud real live200/ready autenticado200 del mismo UUID/head/manifest por TLS CERT_REQUIRED/hostname; no abreSQL. Solo entonces escribe intento auditable, archiva marker y emite reopen.json; fallo al registrar final restaura marker. Recibos F7 anteriores sin HMAC no se promueven ni sobrescriben. Runtime/workers nuevos comparten state/maintenance.json; negocio bloqueado503, endpoints de salud monitor disponibles para comprobacion, sin bypass del runtime local historico. No se llamo reopen ni health real en este host.

Plantillas empaquetadas operations/\*.task.xml.template para API al arranque y pasadas recurrence/notifications/webhooks, backup y restore-verify periodicos, cuenta dedicada/LeastPrivilege/IgnoreNew/reinicio acotado/presupuesto aprobado; no contrasenas en XML ni registro automatico. Worker distribuible deriva funciones f9/f12 por AST/SHA sin modificar originales y ejecuta solo runtime/head0011/pasada<=100/principal aprobado cuando corresponde. API dispone de logging tecnico rotativo fijo/privado/acotado; no rota historia/audit_events como logs. Backup/restore son **plantillas de contrato para agente operativo aprobado y perfil privado/destino UNC real**, no un agente ya instalado, credencial administrativa automatica o almacenamiento off-host homologado. Custodia titular/suplente y prueba de claves fuera de este host son gates del piloto. record-restore mide RPO/RTO desde recibo de restore verificado/destino UUID y timestamps con zona; no simula un restore ni convierte objetivos24h/4h en SLA.

**Validacion final:** PG0 **715 aprobadas/108 omitidas/13 advertencias/129.92s**, Ruff backend y pip check aprobados. Tests incluyen Ed25519 valido/tampering ZIP-manifest-firma/clave equivocada, claves fuera delrepo, SBOM determinista, alias de auditoria, reopen positivo y siete rechazos/fallo de recibo, fencing sin engineSQL, XML/worker AST/medicion/logging. Dry-run genera dos ZIP iguales, SBOM igual, firma con par efimero externo y verify-signature real/CLI extraido; resultados/SHA/public fingerprint en evidencia, privado de prueba eliminado al acabar. No se afirma confianza de firmante real por ese test. Nueve rectores validados por enlaces/anclas/fences/JSON/JSONC/diff; huella/evidencias de cierre de esta etapa separadas de los ZIP/manifiestos historicos F7.

**Estado del entorno observado:** baseline de esta sesion no tenia listeners5432/8000/8443;8445 cerrado y sellos0. No se arrancaron ni reiniciaron para cumplir la lista, no hubo SQL administrativo ni runtime/capturas/PG1; fuente ocoteAppDatabase no consultada ni modificada por esta etapa. Su ultimo inventario certificado sigue siendo cierre F7:0011/72/12 y PG1802/802, no se presenta como medicionSQL nueva. Hashes de protegidos/locks conservados y evidencia de no intervencion en baseline/final manifiesto. Etapa3 solo en host limpio distinto y con nueva aprobacion; pasos exactos en guia05-seccion11.

**Estado vigente: bloque final F7 cerrado local/sintetico, Setup Wizard y empaquetador/actualizador in-house (2026-11-27).** [Acta final/evidencia](#cierre-local-del-bloque-final-f7-setup-y-distribucion-2026-11-27) sustituye bloqueos/residuos pendientes inferiores en lo actualizado: revision03/huella69653b18 intacta, residual exacto aprobado eliminado, UUID1/1/0 omitidas/51.09s y PG1 completo802/0 fallidas/0 omitidas/12 advertencias/1117.23s. Paquete extraido/setup0011/no-op/admin/DPAPI/sellado-bloqueo/backup cifrado/restore/preservacion realmente acreditados. Todos los sellos revocados, origen0011/72/12 terminales/filas-seguridad-raiz intactos READ ONLY/UUID0/constraints sin validar0/mantenimiento ausente. PG15972/API18636/UI24780 conservados/salud200/200/403 directa-proxy/TLS estricto/8445 cerrado/54 protegidos intactos. No source apply/reinicio ni PowerShell; solo nueve documentos cambian despues de gates, hashes finales separados. No firma/host cliente/homologacion de conectores-ClamAV-proveedores-custodia-off-host reales ni E2E integrado por este cierre; no repetir admin/gates/UUID/sellos sin nueva autorizacion/captura propia.

**F7 final: UUID completo aprobado, PG1 interrumpido por timeout, no cierre (2026-11-27).** [Acta vigente/revision03](#f7-final-uuid-aprobado-pg1-interrumpido-por-timeout-y-revision03-2026-11-27) sustituye los bloqueos inferiores en lo actualizado: UUID1/1/0 omitidas/50.72s bajo revision02/7e53; PG1 excedio1200s sin resultado final, sellos revocados, una UUID residual sin sesiones pendiente de limpieza autorizada con captura nueva. Origen0011/72/12/hashes de filas-seguridad intactos READ ONLY/PG15972/API18636/UI24780 sin reinicio/salud200/200/403/TLS/8445 cerrado. Driver/tests corregidos localmente: logs directos, presupuesto dentro del TTL60min sin renovar/reserva180s, Job Object de hijos propios y cleanup acotado; PG0694/108 omitidas/Ruff/pip. Nueva huella69653b18877a5aa7da30b7d9e23da658adaaa8d2c1d32029415cb30dc4752b7c/230 archivos/revision-03 con pending_uuid_cleanup explicito. No usar revision02 ni afirmar UUID0/PG1 aprobado/cierre final.

**Estado vigente F7 final: Corte2 bloqueado en boveda/correcciones integrales locales validadas, no cierre (2026-11-27).** [Resultado y siguiente paso](#f7-final-corte2-bloqueado-en-boveda-y-correcciones-locales-2026-11-27): UUID1 fallo23.53s tras instalar0011/no-op/admin/sellar; no PG1, sellos revocados. Corregidos secret_version/limite de excepciones, restore desde cifrado autenticado, fixture con backend extraido y gate JUnit sin omision.40 focales/PG0686/108 omitidas/Ruff/pip, nueva huella7e53bbd889f84719192be5d9e220cb27b4c4dbd0ae8b1224bcbc29a3babf119a/230 archivos/revision-02. Origen0011/72/12 y hashes completos/seguridad preservados READ ONLY/UUID0/sellos0;54 protegidos intactos/API18636/UI24780 sin reinicio/8445 cerrado. Nueva captura visible y confirmacion de revision-02 antes de repetir gates; no reutilizar eb97/revision-01 ni declarar cierre/homologacion por correccion local.

## 25. Bloque Final F7 Corte1 (2026-11-26)

### Cierre Local Del Bloque Final F7 Setup Y Distribucion (2026-11-27)

El titular confirmo **nueva captura sellada con revision-03** y autorizo exclusivamente limpiar **ocote_f2_test_fd6cccd3e48343f6939e71fbe0f08035** y ejecutar de inmediato UUID/PG1 sin editar codigo antes ni intervenir origen/PG15972/8000/8443. Se verificaron DPAPI/contexto/TTL/manifest SHA256**636bde8d5778efc109a6c28564e3c03872dd57ff28930eaacd8d224af78b78c8**,230 archivos de huella **69653b18877a5aa7da30b7d9e23da658adaaa8d2c1d32029415cb30dc4752b7c** y239 hashes incluidos nueve documentos; el driver y wrapper no modificaron codigo/tests/config/docs durante los gates. **Corte2 completo aprobado: el bloque final F7 queda cerrado local/sintetico.** F1-F12 conservan sus cierres; este cierre no ejecuta una release adicional sobre ocoteAppDatabase ni equivale a firma/entrega/homologacion productiva.

**Evidencia privada de esta corrida:** **LOCALAPPDATA/OCOTE/f7-delivery-cut2/441e6c67-9920-499b-b3eb-a423ae4c8d87**. approved-input.json registra aprobacion y presupuesto sin secreto; gates conserva logs directos, JUnit y resumentes; stage-summary.json exit0/all_administrative_seals_revoked=true/source_apply=false y gates/complete.json acredita uuid_install_upgrade=passed/pg1=passed. El residual exacto autorizado fue validado por identidad PG18.4/directorio/owner ocote_migrador/sesiones0 y eliminado sin FORCE antes de pruebas; approved-existing-cleanup-complete.json contiene solo ese nombre. No se elimino otro destino previo, no se reutilizaron permisos PID19700/13608 ni sellos anteriores.

| Gate real final                                           | Resultado acreditado                                                                                                                |
| --------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| Ensayo dedicado paquete extraido/instalacion/upgrade UUID | 1 aprobada/0 fallidas/0 errores/0 omitidas/**51.09s** (JUnit51.031s)                                                                |
| PG1 completo despues de UUID                              | **802 aprobadas/0 fallidas/0 errores/0 omitidas/12 advertencias/1117.23s** (JUnit1117.213s)                                         |
| Revocacion y limpieza del driver                          | finally total, codigo0; UUID0 independiente y ausencia de sellos/mantenimiento de origen                                            |
| Gates locales previos sin cambios de codigo posteriores   | PG0694/108 omitidas/Ruff/pip aprobados; Angular230/Architect434.15kB/visual18-14-143 intactos                                       |
| Verificacion de origen/servicios posterior                | READ ONLY/ROLLBACK/filas-seguridad-raiz intactos,0011/72/12 terminales, salud200/200/403/TLS estricto/PIDs conservados/8445 cerrado |

**Contenido del ensayo positivo:** verifico y extrajo el ZIP164 aprobado de revision03, **6068263 bytes/SHA25607be417a9d00d5b3f1cab01514bb62b49bd1f487699338b92247b320d2839d9c**. El proceso harness ejecuto los modulos/soporte del backend realmente extraido, sin PGPASSWORD ni DSN de origen heredados; runtime y migrador separados por stdin privado, no argumentos/log. Probo codigo inicial consumible/sesion/origen, ambos roles/identidad/grants/btree_gist, Alembic0001-0011/72 tablas/segunda corrida comparada no-op/constraints, primer admin Argon2id/auditoria/DPAPI256/RSA3072/CSRF/origen HTTPS y ledger de instalacion en UUID. Verifico sealed irreversible, denegacion a reenvio/reinstalacion con estado persistente y bootstrap sin password migrador. Upgrade0011->0011 bajo lock/quietud/mantenimiento aislado genero backup AES-GCM/DEK envuelta/contexto/SHA, descifro y autentico a temporal privado, ejecuto pg_restore real en otra UUID y comparo catalogo/ACL/seguridad/grants/boveda. Raiz/bootstrap/usuario/password hash/configuracion/historia previos conservados; solo ledger nuevo de update dentro de UUID, nunca origen. Sin dumps planos residuales; la reapertura del update queda explicitamente pendiente **solo dentro de la UUID de ensayo**, luego eliminada por fixture, no representa mantenimiento del origen.

**Evidencia de ambos casos:** ensayo dedicado y repeticion dentro de PG1 terminaron aprobados; copias privadas sin descifrar en uuid-evidence y uuid-evidence-manifest.json. Caso pytest-796: release de update aislada **d5afab18-f92c-4683-a3da-f0e0925660a1**, backup plaintext546417 bytes antes de cifrar; caso pytest-797: **e4e2248e-bdd3-49f7-8cf0-90561c6c0a7c**,546413 bytes. Los recibos contienen SHA/tamanos/contexto/verified_at/estado sealed y claves envueltas, no secretos planos; despues de verificar el restore solo quedan los .dump.enc/metadatos protegidos y cero .dump. Estos ID no son releases del origen, cuyo ledger permanece12 terminales. Logs/JUnit/recibos y ZIP probado no se sobrescriben al actualizar documentos.

**Verificacion independiente posterior a la revocacion:** closure-verification.json a2026-11-27T08:53:58Z mediante **ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK** confirma identidad exacta PG18.4/127.0.0.1:5432/ocoteAppDatabase, head20261126_0011/**72 tablas/12 releases terminales (11 succeeded/1 failed historico)**. Hash de snapshot de todas las filas y catalogo completo de seguridad igual al baseline previo de7088, instancia331b3cce-401c-468e-b1c8-3b0ede344fc8 y raiz F12 SHA25608dd2b0cfd5fa274ed2c953e81bc8da157c92680201019d80462fd56940bd8c4 intactas. **Cero UUID, cero constraints sin validar, cero sellos administrativos, sin mantenimiento de origen**; codigo fuente y54 protegidos sin cambios. No API de setup/actualizacion ni fixtures se ejecutaron contra el origen ya sellado, nunca se trato como virgen ni se aplico0011 otra vez.

**Servicios sin intervencion:** PG**15972**, API**18636/127.0.0.1:8000** y UI**24780/https://localhost:8443** conservan listeners/PIDs, sin detener ni reiniciar. Salud live200/ready autenticado200/ready sin token403, tanto directa como por proxy8443; token solo en memoria de cliente local, no SPA/log. TLS con CA local explicita/**CERT_REQUIRED/hostname**, sin bypass o cambio de confianza SO; **8445 cerrado**, SSL/AUTH_ORIGIN/Secure intactos. La UI activa no se reinicio para esta entrega, no se acredita nuevo E2E navegable en el cliente integrado cuya confianza del certificado autofirmado sigue pendiente. Visual sintetico anterior1280/360 CSS/AA muestreada y Angular230 son evidencia separada, no homologacion WCAG completa por el resultado PG.

**Cierre documental y paquete probado:** se actualizan los nueve rectores solo despues de la validacion final, conservando todas las actas de fallos/timeouts/recuperaciones. Huella tecnica230 archivos **69653b18...** permanece igual; los hashes finales de documentos y evidencia quedan en un manifiesto de cierre separado bajo esta corrida. El manifest revision03 y ZIP ejecutados quedan inmutables/historicos, no se regeneran con textos de cierre para fingir que otro ZIP fue el ensayado; ya no constituyen autorizacion administrativa reutilizable. Se validan enlaces/anclas/fences/JSON/JSONC/diff y diagnosticos, sin nuevos gates de negocio ni conexiones administrativas por documentar.0001-0011/helpers/scripts/public/logos/locks y evidencias protegidos, sin commits/reset/ramas por el agente.

**Alcance real y siguiente etapa:** F1-F12 y bloque final F7 cerrados **local/sintetico**, incluido Setup Wizard web y empaquetador/actualizador in-house. Falta firma por identidad/canal de confianza aprobados y entrega/ensayo en host del cliente; conectores/proveedores/ClamAV/almacenamiento/custodia/recuperacion off-host reales requieren homologacion y aceptacion operativa propias antes de datos reales/produccion. No proveedores/custodios/contactos inventados ni modulos activados automaticamente; cargas siguen fail-closed segun configuracion real. Cierre local no es SLA, firma, certificacion de nube/otro SO o aceptacion cliente. No mas capturas/gates/UUID/admin/limpieza/retiro PID por permisos consumidos: cualquier operacion nueva requiere autorizacion visible propia, nunca renovar/reutilizar sellos ni arrancar setup sobre origen.

### F7 Final UUID Aprobado PG1 Interrumpido Por Timeout Y Revision03 (2026-11-27)

El titular confirmo captura nueva ligada a revision-02 y autorizo correr inmediatamente sin cambios previos bajo huella **7e53bbd889f84719192be5d9e220cb27b4c4dbd0ae8b1224bcbc29a3babf119a**, manifest SHA256**0cbe5415f1b8242fb88d54484d557d67b0cab5071aff1de196849dc2865d9180**. Sello existente/DPAPI/contexto/TTL y239 archivos verificados, PG15972/mantenimiento ausente. Se ejecuto el driver congelado sin cambios durante los gates; evidencia privada **LOCALAPPDATA/OCOTE/f7-delivery-cut2/0f1abbc6-b8c2-4da5-8e29-0bf4399eac7c**. **UUID aprobo, PG1 no completo; bloque final sigue abierto.** No apply0011/source_release ni reinicios de origen/API/UI, no PowerShell.

**UUID positivo:** JUnit tests1/errors0/failures0/skipped0, **1 aprobada/50.72s**. Ejecuto backend y soporte extraidos del ZIP164 aprobado/SHA256**8c0f226631a0553657b0d5e5e760d9a541db65f2e7b84436b1e4941632fdbe0a**, sin PGPASSWORD/DSN de origen heredados. Instalacion limpia0011/72 tablas/segunda corrida comparada no-op/grants/admin Argon2id/DPAPI/ledger, codigo inicial consumido/bloqueo postseal/estado persistente no reabrible, bootstrap sin password migrador, update0011->0011 con backup AES-GCM/restore desde descifrado autenticado/catalogo-ACL-boveda/raiz-bootstrap-historia preservados. Mantenimiento del update quedo deliberadamente retenido **solo dentro de la UUID**, a la espera de reapertura explicita; origen no entro en mantenimiento. Recibos/estado sellado/backup cifrado copiados sin descifrar desde temporales pytest a uuid-evidence y uuid-evidence-manifest.json. Gate dedicado aprobado sin omisiones no equivale por si solo a PG1 completo ni host cliente homologado.

**PG1 interrumpido:** driver lo inicio despues de UUID y subprocess.run alcanzo **timeout fijo1200s**; retorno general1/TimeoutExpired, sellos revocados por finally del driver y wrapper. El driver anterior solo escribia pg1.txt despues de terminar subprocess.run: al expirar se perdio stdout/stderr parcial y **no quedaron pg1.txt/pg1.xml/resumen final**, por lo que no se conoce ni se inventa numero final de aprobadas/fallidas, ultima prueba o causa funcional interna. stage-summary.json acredita exit1/revocacion/source_apply=false. No repetir PG1 con token en memoria/sello eliminado, no contar timeout como aprobado. Inspeccion Win32/cwd no encontro pytest propio activo; metadatos PG READ ONLY mostraron una UUID residual sin sesiones. No se oculto ni elimino usando privilegios runtime.

**Residual pendiente, nombre exacto:** **ocote_f2_test_fd6cccd3e48343f6939e71fbe0f08035**, owner **ocote_migrador**, sesiones **0**. Por sello revocado no se ejecuto DROP ni se uso runtime como administrador. timeout-process-diagnostic.json y timeout-preservation.json conservan procesos/metadatos, sin password/queries/datos. La nueva aprobacion registra exclusivamente ese nombre en **pending_uuid_cleanup**; una captura nueva ligada al SHA de revision03 y confirmacion explicita son necesarias para limpiarla y reensayar. Nunca usar wildcard destructivo, FORCE, cambiar owner/grants, borrar ocoteAppDatabase ni terminar backend ajeno. **Hay1 UUID residual: no afirmar cero hasta limpieza comprobada.**

**Preservacion independiente:** consulta ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK confirma snapshot de todas las filas y catalogo de seguridad identicos al baseline anterior; head0011/72 tablas/12 terminales, instancia/raiz y datos/configuracion/historia originales intactos. Salud directa8000/proxy8443 **200/200/403**, TLS CERT_REQUIRED/hostname/CA local explicita sin bypass global; PG15972/API18636/UI24780 conservados,8445 cerrado/mantenimiento origen ausente/sellos0.54 protegidos intactos; no repetir permisos de recuperacion PID19700/13608, ya consumidos.

**Correccion local de orquestacion, sin nuevo SQL administrativo:** solo **backend/tools/delivery_cut2.py** y **backend/tests/test_delivery.py** cambian respecto a revision02; instalador/actualizador/fixture empaquetado/backend producto/frontend conservan bytes ya aprobados en UUID. El driver sustituye1200s arbitrarios por presupuesto restante de captura, **sin renovar TTL60min y reservando180s** para parada/limpieza; UUID mantiene techo600s. Logs stdout/stderr privados directos con pytest -u/-vv/duraciones, disponibles aun en timeout. Antes de reanudar el nuevo proceso crea/asigna Job Object Windows kill-on-close (no asigna PostgreSQL/API/UI existentes), de modo que un timeout cierra solo sus descendientes propios, no deja launcher/harness con credenciales en memoria. Tras cada gate limpia UUID creadas durante el ensayo con captura aun vigente; si expiro, falla cerrado y registra pendiente en vez de administrar sin permiso. Antes del gate limpia solo residual preexistente nombrada en manifest, y cualquier UUID previa no aprobada bloquea. Identidad postgres/PG18.4/directorio local esperado, patron UUID, owner ocote_migrador y sesiones0 obligatorios; DROP identificado sin FORCE y recibo privado, sin operar en origen. Nuevos tests usan mocks y LOCALAPPDATA sintetico; el test nativo solo ejecuta un Python benigno en su Job Object, nunca PG.

**Gates locales de revision03:** **PG0 completo694 aprobadas/108 omitidas/12 advertencias/48.47s**, Ruff backend/pip check/diff aprobados. Nueve focales iniciales de timeout/log/Job/limpieza y seis del slice limpieza pasan; total suite local vigente694. Frontend230/Architect434.15kB/visual18-14-143 y paquete/backend previo se conservan como evidencia anterior, no se reejecutan para falsear cobertura PG. Nuevo paquete con documentos actualizados se genera/verifica por SHA completo/exclusiones/licencias/reproducibilidad, sin firma ni homologacion.

**Nueva aprobacion tecnica:** huella **69653b18877a5aa7da30b7d9e23da658adaaa8d2c1d32029415cb30dc4752b7c**,230 archivos; nueve documentos por hashes adicionales. Ruta **LOCALAPPDATA/OCOTE/f7-delivery-cut1/4ab45c40-fa3c-4036-88a4-5d87de90df7b/revision-03/manifest.json**, con pending_uuid_cleanup exacto indicado arriba; revision02/7e53 y sus gates quedan inmutables/historicos, no autorizan bytes nuevos. No captura nueva ni limpieza real tras el timeout. Antes de continuar, titular confirma revision03/huella y ejecuta la tarea visible con ese manifiesto: primero limpieza exclusiva del residual validada y despues UUID completo/PG1 con presupuesto del sello, revocacion total en finally y verificacion final. No cierre final F7/entrega cliente/firma/ClamAV/conectores reales por este estado parcial.

### F7 Final Corte2 Bloqueado En Boveda Y Correcciones Locales (2026-11-27)

El titular confirmo otra captura nueva en la tarea visible **OCOTE F7 final: credencial administrativa (solo Corte2)**, con mensaje de sellado, y autorizo UUID/PG1 bajo huellaeb97bb06/revision-01. Preflight verifico existencia del archivo antes de leer, DPAPI/contexto/TTL3568s/manifiesto SHA256373b026246d4fd4ee25922f66a96b1051e13ba701135a184e29f9b8753411ead y239 archivos/ZIP164/SHA2565130cbfc9c90af112f7c7b722a747aa3fd0b570691c64f514e01b5154d8ba3ae intactos. init-dev --check aprobo PG18.4/15972 existente. **Corte2 no cerro: ensayo UUID fallo y PG1 no se inicio.** Esta acta sustituye la espera de Corte1 en lo actualizado, no sus hashes historicos ni F1-F12; conserva evidencia preliminar y no autoriza reutilizar sellos.

**Recuperacion anterior, permisos consumidos:** el preflight previo encontro cluster detenido y revoco sellos antes de ensayar. PID19700 inexistente/WinError87 dos veces/5432 libre fue respaldado con ACL privada y SHA256c762bf6bafe17d695938ee69b111bc551f381168a792b3d403af217c5fe97923, revalidado y retirado solo tras pregunta visible aprobada. El arranque via pg_ctl capturado quedo ligado al wrapper; al limpiar wrappers propios7524/27256 termino tambien su PostgreSQL hijo13608. Se informo el error y se pidio otra autorizacion exclusiva: PID13608 inexistente/WinError87/puerto libre, backup privado SHA256b25e055daffe83f3f99e1de29de5e7f32130e725139d2aac2e0c432dd79ebbc5/retirada puntual autorizada. PostgreSQL se arranco finalmente como postgres.exe en terminal persistente independiente **PID15972**, sin wrapper pg_ctl ni reset/restore/creacion de base. init-dev --check completo y consulta runtime READ ONLY/salud200/200/403 directa-proxy/TLS estricto aprobaron; API18636/UI24780 no reiniciadas. Permisos19700/13608 agotados, nunca permiso general para otro PID. Evidencia privada **LOCALAPPDATA/OCOTE/f7-delivery-preflight/307fd7c5-9071-43f2-9163-b830d6074003**, incluido pid13608 y recovery-result.json. Otro intento posterior solo fallo al leer captura (VAULT_UNAVAILABLE) antes de SQL/UUID/PG1, sin atribuirlo a password incorrecta: **f7-delivery-cut2/b97dadbe-769f-411e-b01a-9d0e56ea4ce9/preflight-blocked.json**, sellos revocados. Finalmente la captura confirmada en este intento si existia y fue leida correctamente.

**Intento real fallido:** evidencia privada nueva **LOCALAPPDATA/OCOTE/f7-delivery-cut2/7088caa7-7766-4fe0-9e98-ce31fa3e4370**. ZIP aprobado verificado/desempaquetado y baseline ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK de origen0011/72 tablas/12 terminales (11 succeeded/1 failed historico)/UUID0. tools.delivery_cut2 ejecuto primero test_delivery_postgres.py: **1 fallida/4 advertencias/23.53s**. El fixture alcanzo instalacion limpia0011/segunda corrida comparada no-op/72 tablas/grants/admin Argon2id/DPAPI/sellado y sus asserts, pero fallo al invocar upgrade, antes de crear mantenimiento/dump/ledger de update; directorio upgrade vacio. No se declaran cubiertos por ese fixture los negativos post-sellado que aun no tenia. Driver devolvio DELIVERY_GATE_FAILED y revoco todos los sellos en finally; no pg1.txt ni apply en origen. stage-summary.json/package-verification.json/source-before.json/log UUID conservados.

**Causa demostrada:** verify_vault seleccionaba **e.version** de encrypted_secrets, cuya columna real es **secret_version**; ademas connection_options envolvia yield y transformaba cualquier excepcion de upgrade en SETUP_CONNECTION_UNAVAILABLE503, ocultando SQLSTATE/etapa. El modelo y una comprobacion runtime READ ONLY/LIMIT0, con ROLLBACK separado por caso, acreditan SELECT e.version -> **42703**, SELECT e.secret_version -> valido, sin filas o escrituras. failure-diagnosis-readonly.json conserva solo esos metadatos. La misma verificacion confirma hashes completos de snapshot y catalogo de seguridad identicos al baseline, cero UUID/sellos y PG1 no ejecutado. No se relajo ningun CHECK, funcion de guarda, rol/grant, TLS o migracion0001-0011.

**Correcciones en bloque, aun sin reensayo PG real:** consulta secret_version y regresion de descifrado con version7; preparacion DNS/CA/recursos separada del consumidor para no ocultar sus errores, manteniendo503 sanitizado ante conexion realmente caida. Restore ahora toma un descifrado AES-GCM autenticado del .dump.enc/contexto instancia-head-SHA, no el dump original; verifica hash y borra plaintext original/temporal con finally incluso ante fallo, sin restaurar contenido no autenticado. Pruebas de corrupcion, limpieza y propagacion de errores aprobadas. El fixture futuro extrae el ZIP especifico del nuevo manifiesto y ejecuta **su backend/soporte distribuidos** en subproceso sin PGPASSWORD ni DSN de origen heredados; roles runtime/migrador solo por stdin, nunca argumentos/logs. Destinos solo UUID autorizadas, codigo inicial consumido/bloqueo post-sellado/reinicio del estado denegado/admin unico/no-op/raiz-bootstrap-historia preservados. Diagnostico por etapa/tipo/SQLSTATE/objetos con allowlist, no SQL/params/passwords. Driver pasa OCOTE_DELIVERY_APPROVAL, registra JUnit y exige tests>0/sin omisiones UUID para evitar falso exito; revoca todos los relevos administrativos en finally. Tests de revocacion usan LOCALAPPDATA sintetico para no tocar sellos reales durante PG0.

**Validacion local del lote:** **40 focales**, **PG0 completo686 aprobadas/108 omitidas/12 advertencias/22.28s**, Ruff backend y pip check aprobados. Unico ensayo PostgreSQL nuevo sigue omitido en PG0; ni captura nueva ni reintento administrativo tras el fallo. Frontend/locks/scripts/logos/revisiones/helpers historicos no cambiaron, por lo que Angular230/Architect434.15kB/56 archivos de dist/visual18-14-143 permanecen evidencia previa intacta, no prueba de compatibilidad PG del lote corregido. Se reempaqueta y valida ZIP determinista/exclusiones/licencias/manifiesto con los bytes nuevos; checksum no equivale a firma o homologacion cliente.

**Nueva aprobacion tecnica para futura decision:** huella **7e53bbd889f84719192be5d9e220cb27b4c4dbd0ae8b1224bcbc29a3babf119a**,230 archivos; seis propios cambiados respecto a eb97: app/services/installation.py, tools/delivery_upgrade.py, tools/delivery_cut2.py y tests/test_installation.py/test_delivery.py/test_delivery_postgres.py bajo backend.54 protegidos intactos; nueve documentos por hashes adicionales. Nuevo manifiesto **LOCALAPPDATA/OCOTE/f7-delivery-cut1/4ab45c40-fa3c-4036-88a4-5d87de90df7b/revision-02/manifest.json**, ZIP y SHA256/bytes/evidencia local en ese directorio. **eb97/revision-01 queda historica y no autoriza estos archivos.** No regenerar una aprobacion silenciosamente si vuelve a cambiar codigo/tests/docs; revalidar todo y pedir confirmacion de la huella/manifiesto nuevos.

**Estado y siguiente paso:** origen sigue sellado0011/72/12 terminales/historia/raiz y hashes de filas-seguridad preservados, UUID0/sellos0/mantenimiento ausente; PG15972 persistente/API18636/UI24780 intactas/8445 cerrado. Para repetir Corte2, titular ejecuta captura visible nueva con **revision-02/manifest.json** y confirma huella **7e53bbd8...**; TTL60min/contexto F7 propio, nunca renovar/reutilizar la revocada. Primero ensayo empaquetado UUID completo y solo con exito PG1 completo; no apply0011 ni cambios al origen. Si aparece otro fallo real, conservar evidencia y corregir todos los observables antes de nueva decision/captura. **Bloque final aun abierto, sin cierre local final ni homologacion cliente/proveedor/ClamAV/custodia/off-host/firma por estas correcciones.**

**Revision final01 de Corte1:** antes de emitir cierre se detecto que una BD sin tablas pero con tipos propios podia superar la guarda inicial. Se agrego rechazo de tipos de usuario/extensiones no aprobadas, permitiendo solo tipos de btree_gist y dependencias internas derivadas; prueba negativa sintetica aprobada, PG0 completo **679/108 omitidas/12 advertencias/17.64s**, Ruff/pip aprobados. Solo cambiaron installation.py y su test respecto a la huella preliminar7c4bd9a5; esta ya no es aprobacion vigente y el driver rechaza sus hashes. **Huella vigente eb97bb06304c896a15b2404e92047ff31fb590c93a3303fb346c2b525a038590**,230 archivos; nueve documentos por hashes adicionales. Evidencia final y unica aprobacion para futura captura: **LOCALAPPDATA/OCOTE/f7-delivery-cut1/4ab45c40-fa3c-4036-88a4-5d87de90df7b/revision-01/manifest.json**. Intento preliminar/ZIP/manifest conservados sin sobrescribir; usar solo revision-01 y no reutilizar ni renovar sellos. Sin PostgreSQL/captura/UUID/servicios nuevos por esta correccion.

**Autorizacion nueva del titular: Setup Wizard web y empaquetador/actualizador in-house, en dos cortes.** Este bloque final deja de estar diferido; no reabre F1-F12 ni autoriza reaplicar0011. Corte1 tecnico implementado/validado localmente; Corte2 real aun no ejecutado y requiere nueva decision/captura visible propia. Autorizacion26/11 y resultados locales27/11. **ocoteAppDatabase existente ya esta sellada: ultimo estado SQL verificado por cierre F12 es20261126_0011/72 tablas/12 releases terminales (11 succeeded/1 failed historico). Nunca instalacion virgen.** No conexiones SQL nuevas para este Corte1, por lo que no se presenta ese inventario como una medicion SQL nueva.

**Entregado en codigo:** esquemas/servicio/routers setup, runtime normal403 sin depender de salud BD, bootstrap explicito solo directorio nuevo/Windows DPAPI, emparejamiento consumible una vez/capacidad de sesion solo memoria/TTL15min sin renovacion, origen HTTPS/loopback/anti-CSRF por capacidad y Origin. Prueba READ ONLY de runtime/migrador separados/atributos sin privilegios/pin DNS-IP/PG18-UTF8/base exacta/extension/grants, verify-full/CA publica para gestionado y prueba ligada a todos los campos10min. Instalacion revalida bajo lock/estado durable installing antes de DDL, Alembic0011/segunda corrida comparada no-op/72 tablas/constraints/grants, primer admin Argon2id/auditoria/instancia/raizDPAPI/RSA3072/CSRF/bootstrap runtime sin password migrador/CAS ledger y sealed irreversible. Estado previo/esquema/usuarios/sello403/409, BD inaccesible503, fallo parcial recovery-required; sin reset, defaults o seeds. No tablas/revision nuevas;0001-0011 intactas.

**Distribucion:** tools.delivery package/verify/setup/runtime/upgrade; delivery_build.cjs usa Architect oficial y recibo de hashes de56 archivos de dist; package exige coincidencia exacta del recibo. ZIP orden/timestamp/permisos estables, manifiesto SHA256/tamanos/head/windows-x64/Python3.12/PG18 y verificacion de todo payload, archivos extra/duplicados/rutas/enlaces rechazados. Backend/migraciones/frontend/licencias/env.example documental/comandos install/start/update/dependencies y soporte puro AST del comparador F1/F2/F8/F11 con procedencia por hash; no CLI historicos ni delivery_cut2/visual/build cliente, datos, .env, .venv, .local, node_modules, logs, backups o tests. Actualizador0011->0011 separado: hash de confianza por canal externo, lock persistente/config lock/quietud/mantenimiento, dump privado transitorio y backup AES256-GCM con DEK envuelta por raiz, restore UUID previo bloqueante/catalogo/ACL/seguridad/grants/boveda, preservacion/ledger propio y reapertura pendiente explicita. Nunca regenera raiz/admin/config ni restaura sobre origen. ZIP de Corte1 es ensayo sin firma, no autentica emisor ni es entrega homologada; firma/custodia/canal de confianza cliente requieren identidad aprobada, no inventada.

**Frontend:** /instalacion lazy publico solo para canal de bootstrap, cuatro pasos Material21/logos oficiales/tokens/radios8px, NO_SESSION para capacidades distintas de sesion de negocio, secretos en memoria/no storage/limpieza al salir, errores sanitizados/request_id y bloqueo ante estado desconocido/sellado; redirect /login tras sellado o instancia sellada, sin bajar Secure/SSL/AUTH_ORIGIN. Se corrigio selector del stepper vertical a aria-current=step y se cubrio transicion con DOM real, sin ocultar fallos de visual. Proceso cliente puede servir SPA con TLS explicito o proxy HTTPS aprobado y activar runtime sellado por delegacion ASGI sin duplicar contexto/cookies.

| Gate Corte1                            | Resultado                                                                                                                                             |
| -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| PG0 completo, OCOTE_RUN_PG_TESTS=0     | 679 aprobadas/108 omitidas/12 advertencias/17.64s;33 focales setup-distribucion                                                                       |
| Ruff backend/pip check                 | Aprobados, ninguna dependencia nueva/locks intactos                                                                                                   |
| Angular ChromeHeadless completo        | 230/230 aprobadas, seis de setup incluidas; advertencias Karma historicas sin fallo                                                                   |
| Produccion Architect oficial           | success=true/434.15kB iniciales/56 archivos de frontend, typecheck/budgets intactos                                                                   |
| Visual sintetico1280/360 CSS           | 18 capturas/14 peticiones API interceptadas/143 muestras de contraste activo AA/cero errores o overflow;8445 cerrado                                  |
| Paquete dry-run/exclusiones/manifiesto | Dos ZIP del mismo input identicos; verificacion exhaustiva/arbol extraido/entrypoint help aprobados; licencias incluidas; hashes en evidencia privada |
| Documentacion nueve rectores           | Enlaces/anclas/fences/JSON/JSONC/diff y diagnosticos focales; resultados finales en manifest privado                                                  |

**Huella Corte1:** **eb97bb06304c896a15b2404e92047ff31fb590c93a3303fb346c2b525a038590**,230 archivos de codigo/tests/configuracion/locks/protegidos; JSON canonico files, no incluye nueve documentos para evitar ciclo. El manifiesto final incorpora ademas sus hashes y el SHA256/bytes/manifiesto del ZIP fuera del checkout. Evidencia privada **LOCALAPPDATA/OCOTE/f7-delivery-cut1/4ab45c40-fa3c-4036-88a4-5d87de90df7b**, baseline.json/code-fingerprint.json/cut1-runtime-offline.json/package-dry-run.json/manifest.json y copias visuales. No introducir el SHA del ZIP dentro de un documento que el propio ZIP contiene.

**Invariantes observadas offline:**54 archivos protegidos coinciden con baseline, scripts/public/logos/0001-0011/helpers historicos/package-lock/requirements.lock sin cambios. API127.0.0.1:8000 **PID18636** y UIHTTPS8443 **PID24780** conservados por netstat, sin paradas/reinicios; watcher Angular puede recompilar fuentes al editarlas, no es un reinicio de proceso ni una nueva homologacion de UI activa. Cero sellos administrativos activos F7/F8-F12, mantenimiento ausente y8445 cerrado. Sin PG/init-dev/UUID/PG1/admin/capturas/tareas administrativas/PowerShell ni modificaciones de datos/servicios. No se repiten salud ready ni snapshots SQL contra origen solo para documentar.

**Corte2 preparado, no ejecutado:** tools.delivery_cut2 prepare informa secuencia; authorize requiere manifest Corte1/--execute/entrada getpass en tarea visible sin eco, contexto DPAPI propio917442bc-d239-4813-96cf-a29638f8b352/TTL60min/sin renovar. final-gates comprueba cada archivo/aprobacion y presupuesto, ejecuta primero test_delivery_postgres.py (instalacion limpia y update preservando usuario/config en UUID aisladas), despues PG1 completo; cualquier fallo revoca captura propia en finally/conserva evidencia, no aplica en origen0011. Tareas de preparar/build/captura/final-gates separadas, sin dependsOn que dispare captura. Antes de autorizarlas, revalidar manifiesto/huella/artefacto; no reutilizar F8-F12. No declarar cierre final F7/PG real/agente proveedor/custodia/restauracion off-host/cliente/PG gestionado homologados por mocks, gate estructural o este ZIP sin firma. Confianza del autofirmado del cliente integrado sigue pendiente, sin bypass global.

**Estado vigente: F12 cerrada local/sintetico tras release0011 (2026-11-26).** [Acta24 de cierre](#cierre-f12-tras-release0011-2026-11-26) sustituye los bloqueos/esperas/inventarios historicos inferiores: UUID4 aprobadas/26.74s, PG1 completo753 aprobadas/0 fallidas/858.01s, release0617294b-4ae0-4c81-b6a6-d13949467736 complete/succeeded/version2/F12_LOCAL_VERIFIED.0011/72 tablas/12 releases terminales,67 tablas/valores anteriores preservados/cinco nuevas vacias; tres restores UUID reales/catalogo/ACL/grants/boveda aprobados, cero UUID/sellos F8-F12/mantenimiento. API18636/8000 y Angular21/F12 UI24780/https://localhost:8443 actualizadas sin PGPASSWORD/salud200/200/403/main-rutas-lazy-proxy200/TLS estricto con certificado identico/8445 cerrado.0001-0011 inmutables, no repetir gates/apply/admin sin nueva autorizacion/captura. F8-F12 cerradas localmente, no homologacion real ni E2E del navegador integrado por confianza pendiente del autofirmado; Wizard/empaquetador in-house diferidos a trabajo final separado post-F12/nueva autorizacion.

**F11 vigente: contingencia tras aplicar0010 (2026-11-26), no cierre.** [Detalle](#release-f11-bloqueada-tras-aplicar0010-2026-11-26): UUID2/26.99s y PG1536/0 fallidas/918.73s aprobados; drenaje/release iniciados. Backup before/restore UUID/upgrade/boveda aprobados; fallo RuntimeError durante recorded tras migracion/no-op/preservacion. Origen real0010/67 tablas/11 releases (9 succeeded/1 failed/1 running), propia F11 validation/running/version1; mantenimiento conservado/API8000 detenida. Cero UUID/sellos F8-F11, tablas nuevas vacias/raiz y hash before comprobados.0010 ahora inmutable; recuperacion requiere decision explicita/nueva captura, nunca repetir source0009 ni abrir/retirar mantenimiento manualmente. Sustituye estados inferiores en lo actualizado; F8-F10 cerradas/F12 bloqueada/wizard-empaquetador despues de F12.

**F11 vigente: PG1 bloqueado, correcciones locales aprobadas (2026-11-26).** [Detalle](#pg1-f11-bloqueado-y-correcciones-locales-2026-11-26): UUID2 aprobadas/28.41s; PG1 previo528/7 fallidas/865.64s, release_started=false/sin drenaje. Corregidos localmente reloj OIDC, routing/head de tests, IP del cliente, CHECK cerrado de auditoria en0010 y evento/contexto del test webhook. PG0 completo433/103 omitidas/12 advertencias/15.44s, Ruff/pip/diff aprobados; sellos F8-F11/mantenimiento/index.lock/perfiles F11 ausentes, venv compilador retirado y evidencia conservada. Sin conexiones PG/servicios en esta correccion. Ultimo origen0009/58 tablas/10 releases,0010 sin aplicar/67 proyectadas; nueva captura explicita antes de UUID/PG1/release condicionada. Sustituye resumenes inferiores en lo actualizado; F8-F10 cerradas/F11 abierta/F12 bloqueada/wizard-empaquetador despues de F12, sin homologacion.

**Estado vigente F11 (2026-11-26): implementacion parcial, no migrada/cerrada.** [Acta23](#23-f11-autorizada-inicio-y-dependencias): backend/API/worker y UI21 presentes; evidencia previa PG0:406 aprobadas/94 omitidas,152 F11 focales, Angular213/213/build432.79kB/Ruff/pip aprobados. Driver visual reparado/matriz aislada68 capturas1280/360 CSS/142 peticiones API interceptadas/cero errores/8445 cerrado. Flags no habilitables; compatibilidad workers previos0010/herramientas/gates/semantica PG pendientes. F8/F9/F10 cerradas/origen conocido20261126_0009/58 tablas/10 releases,67 proyectadas/0010 no aplicada. Sin BD real/captura administrativa/UUID/PG1/release/reinicio8000-8443 en este paso; no artefacto0010/worker contra0009 ni administracion antes de gates, sin renovar/reutilizar sellos. F12 bloqueada/Setup Wizard y empaquetador in-house posteriores a F12; no homologacion por mocks.

**F10 autorizada/en curso (2026-11-26), no cerrada ni migrada.** Acta22 sustituye solo bloqueos F10 historicos: SMTP/Slack/Teams/Telegram, bandeja/preferencias/reglas y feeds firmados; nueva0009/ocho tablas propuestas sin seeds. F8/F9 cerradas y origen0008/50 tablas/9 releases preservado. F11..F12 bloqueadas y wizard/empaquetador despues de F12. Administracion posterior a gates locales y nueva captura privada visible F10, no autorizacion para repetir0008 ni renovar relevos silenciosamente.

**F9 cerrada local/sintetico (2026-11-26).** UUID0007->0008->no-op/preservacion/protecciones2 aprobadas/13.01s; PG1 final294 aprobadas/0 fallidas/528.27s, una advertencia conocida. Release bf0b4ae8-d7c4-41d4-aeaf-41f64cc19723 aplicada/head0008/50 tablas/9 releases terminales, datos previos preservados/18 tablas nuevas vacias/sin seeds. Tres backups/restores UUID con ACL/no-op/grants/boveda verificados; cero UUID/sin mantenimiento y ambos sellos revocados/ausentes. API8000 live/ready200, Angular21/F9 https://localhost:8443/proxy ready200/bundle comprobado,8445 cerrado; arranque sin PGPASSWORD y AUTH_ORIGIN/SSL/Secure intactos. PG0 previo210/84/Ruff/pip y Angular186/build/visual38 conservados.0008 inmutable: no repetir apply ni administracion sin nueva autorizacion/captura privada explicita. Evidencia4b8ff633-7a73-43f3-af0e-cfb7c29c7b2c y cierre de acta21; pendientes/resultados inferiores anteriores son historicos. No homologacion cliente; F10..F12 bloqueadas y wizard/empaquetador posterior a F12.

**F9 autorizada/en curso, no cerrada:** [acta F9](#21-f9-autorizada-ejecucion-en-curso) sustituye solo el bloqueo F9 anterior. Codigo0008/18 modelos/backend/API/Angular y herramientas propias implementados, sin prueba PostgreSQL F9 ni release. PG0:198 aprobadas/84 omitidas, Ruff/pip limpios; Angular186/186/build421.93kB iniciales y visual38 capturas1280/360 CSS aprobados. Ensayo inicial fallo antes de conexion administrativa; relevos revocados, origen conocido0007/32 tablas/8 releases. Pendientes ensayo UUID/protecciones primero, PG1/release/reinicio tras unica captura privada final. F8 cerrada; sin seeds/dependencias nuevas, F10..F12 y wizard/empaquetador bloqueados.

Version documental: 2.1,2026-11-25 local/2026-11-26 UTC. **F8 cerrada local/sintetico: PG1 final223 aprobadas/0 fallidas**,596.53s/una advertencia conocida, [estado verificable](#estado-f8-tras-la-release0007). Ajuste del flush transaccional validado sin commits adicionales/DDL. PG0 previo147/76 omitidas y Ruff/pip aprobados; Angular175/build/visual1280-360 CSS previos conservados.32 tablas/configuracion/instancia/raiz y codigo durante PG1 preservados, head0007/8 releases intactos, cero UUID restantes; live/ready/8443 en200. Relevo revocado inmediatamente y ausente; futuras operaciones administrativas exigen nueva autorizacion/captura privada. Proveedores/custodia/ClamAV reales pendientes, cargas cerradas; no homologacion cliente. Resto F9..F12 no autorizado; wizard/empaquetado despues de F12. Evidencias F7/F6 siguientes historicas.

Estado vigente: **F6 autorizada/implementada/migrada local/sintetico**, [evidencia y limites](#17-analitica-evaluaciones-y-exports-f6-local-2026-11-25). F5 conserva cierre operativo pendiente segun [seccion11](#11-kanban-timeline-y-evidencias-f5-local). El titular ratifica D03/D08/RN-06, calendario manual y operaciones gerenciales admin/gerente; autoriza avanzar sin fingir aceptacion operativa F5. Almacenamiento/ClamAV reales pospuestos, cargas cerradas, bootstrap preservado, sin seeds. F7 bloqueado. Excepciones D06 sin suplente y D07 soporte Angular/61 alertas de [seccion7](#7-cierre-formal-f1-local) extendidas expresamente a F6 hasta2026-12-24, mismo responsable y limites locales, sin renovacion automatica. Secciones historicas conservan evidencias, no inventario vigente ni aprobacion productiva.

Referencias normativas: [SDD](01-spec-driven-development.md), [arquitectura y datos](02-arquitectura.md), [entorno local](04-entorno-y-portabilidad.md), [entrega/actualizaciones](05-paquetizacion-instalacion-y-actualizaciones.md). RF-01..15/RN-01..07/D01..08/F0..F7 conservados; RF-16..35/RN-08..20/D09..16 son contratos futuros. El inventario diagnostico de seccion1 y actas1..16 son historicos, no reemplazan seccion17 ni autorizan fases nuevas.

## 1. Donde nos encontramos

### Evidencia observada en el workspace

| Area                    | Evidencia                                                                                                                                            | Interpretacion                                                                                                |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| Proyecto                | [package.json](../package.json), nombre ocote-app, version 0.0.0                                                                                     | Angular creado en raiz, no monorepo con herramientas adicionales                                              |
| Framework               | Dependencias Angular ^18.2.x; CLI/build ^18.2.21; TypeScript ~5.5.2                                                                                  | Linea 18.2 declarada, no certificacion de versiones resueltas ni build exitoso                                |
| Render y estilos        | [angular.json](../angular.json): builder application, browser src/main.ts, SCSS, sin opciones server/SSR                                             | SPA sin SSR configurada                                                                                       |
| Componente              | app.component.ts/app.component.html en el diagnostico F0; plantilla inicial retirada por F4, ver seccion10                                           | Componente standalone con titulo ocoteApp y plantilla inicial de Angular en F0; no inventario vigente         |
| Tema                    | [styles.scss](../src/styles.scss)                                                                                                                    | Material 3 define-theme con azure/blue y tipografia Roboto, no tema OCOTE aplicado                            |
| Animaciones             | [app.config.ts](../src/app/app.config.ts)                                                                                                            | provideAnimationsAsync ya registrado                                                                          |
| Bibliotecas             | Material/CDK/animations ^18.2.14, ngx-echarts ^18.0.0, echarts ^6.1.0, vis-timeline ^8.5.6 declarados                                                | Instalacion/declaracion no prueba integracion ni compatibilidad efectiva                                      |
| Instalacion local       | Existen node_modules/ y [package-lock.json](../package-lock.json)                                                                                    | No se modifican; reproducibilidad y peers se verificaran en F1                                                |
| Backend                 | No hay backend/                                                                                                                                      | Python 3.12, FastAPI, SQLAlchemy 2.0 y Alembic siguen planeados; no hay migraciones ni tablas de negocio      |
| PostgreSQL local        | Evidencia previa de database/postgres/bin, database/data/PG_VERSION=18 y database/logs                                                               | PostgreSQL 18.4 Windows activo en comprobacion anterior; proceso no consultado en este cierre                 |
| Conexion                | 127.0.0.1:5432; listen_addresses=127.0.0.1; reglas host locales SCRAM-SHA-256                                                                        | Base exacta ocoteAppDatabase creada vacia; base anterior ocote conservada; credencial exclusiva local en guia |
| Retoma segura           | [init-dev.sh](../scripts/init-dev.sh), [db-start.sh](../scripts/db-start.sh) y [pruebas](../scripts/db-start.test.cjs)                               | Suite de 16 escenarios; ejecucion repetida y --check real desde otra carpeta sin alterar bases previas        |
| Horizontes              | RN-01/RN-02/RN-06 y esquema de planes/objetivos                                                                                                      | start_date/due_date/horizon_type configurables; ya especificado, no implementado                              |
| Actualizaciones cliente | Protocolo en arquitectura y guia operativa                                                                                                           | Alembic, backup automatico y contingencia especificados; automatizacion y restore aun pendientes F1/F7        |
| Modelo ampliado         | 19 diccionarios de tablas en arquitectura; RN-07 y RF-13..15 en SDD                                                                                  | Configuracion, prioridades/horizontes, solicitudes de fecha y releases especificados, no creados              |
| Entrega local/nube      | Guia 05: paquete, dos instalaciones, exports internos y actualizaciones                                                                              | Ningun instalador, proveedor o restauracion certificado por redactar la guia                                  |
| Contexto portable       | [AGENTS.md](../AGENTS.md), [.github/copilot-instructions.md](../.github/copilot-instructions.md), [README.md](../README.md) y cinco documentos docs/ | No requiere historial de chat; aprobaciones siguen siendo puertas                                             |

No hay login/tablas/endpoints/tableros OCOTE implementados. En la entrega anterior de helpers se creo solo ocoteAppDatabase vacia, se preservaron OIDs/catalogo legacy, pasaron 16 mocks y retoma real; backend/.venv y backend/alembic ausentes, node_modules presente. Es evidencia previa, no pruebas reejecutadas ahora ni garantia del estado actual del proceso.

Esta ampliacion solo edita los ocho documentos/instrucciones del diagnostico siguiente; no cambia Angular, scripts, dependencias/lock, .env ni BD. No arranca/consulta servidor ni ejecuta initdb, reset, backup/restore, seeds o migraciones. Verificacion documental: inventario de 19 tablas/FK, ejemplos JSON y referencias locales, preservacion de IDs/tokens y contratos de permisos. Sus limites: no valida SQL ejecutado, diagramas renderizados, seguridad real, builds/E2E, instalacion o recuperacion.

Resultado del chequeo estructural 2.0: 8 archivos, 70 referencias locales con anclas verificadas, 9 bloques JSON parseados, 29 bloques cercados balanceados y 19 entidades ER coincidentes con diccionarios/FK. IDs RF-01..15/RN-01..07/D01..08/F0..7 y tokens principales conservados; diagnostico del editor sin errores y git diff --check limpio. Son comprobaciones estructurales, no prueba semantica exhaustiva ni ejecucion del protocolo cliente.

### Diagnostico de completitud por archivo

Completitud significa especificacion lista para revision, no aprobacion formal ni implementacion.

| Archivo                                                      | Cobertura consolidada                                                                  | Pendiente fuera de este cierre                                     |
| ------------------------------------------------------------ | -------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| [SDD](01-spec-driven-development.md)                         | Matriz rol/menu/ruta/accion/datos, RN-01..07, RF-01..15, API y tokens                  | Ratificar D01..D05/D08 y ejecutar aceptacion por fase              |
| [Arquitectura](02-arquitectura.md)                           | Capas/seguridad, ER y 19 diccionarios, settings/catalogos/locks y topologia local/nube | SQLAlchemy/Alembic, pruebas PostgreSQL y homologacion D06/D07      |
| Este roadmap                                                 | Evidencia previa separada, trazabilidad F0..F7 y puertas/DoD ampliadas                 | Autorizacion y evidencia real de cada fase                         |
| [Entorno](04-entorno-y-portabilidad.md)                      | Retoma local, credencial publica limitada y enlace al protocolo central                | Restore ensayado; no extrapolar helper a cliente/nube              |
| [Entrega](05-paquetizacion-instalacion-y-actualizaciones.md) | Paquete/firma, instalaciones A/B, bootstrap, integraciones/exports y contingencia      | Herramientas, proveedor/SO, backup automatico y pruebas operativas |
| [AGENTS.md](../AGENTS.md)                                    | Lectura, autoridad, limites/permisos/parametros y continuidad sin chat                 | Cumplimiento en cada implementacion; no otorga autorizacion        |
| [Adaptador Copilot](../.github/copilot-instructions.md)      | Entrada del editor y guardrails criticos enlazados a fuente comun                      | No sustituye AGENTS/SDD ni certifica ejecucion                     |
| [README](../README.md)                                       | Entrada, comandos existentes, estado y siguiente paso                                  | No anuncia funcionalidades/instalador como disponibles             |

### Decisiones consolidadas

- Producto: planes/objetivos con horizontes annual/semiannual/quarterly/monthly/custom y rango explicito, incluida meta anual y cruces de anio; ejecucion/evaluacion con trazabilidad que no se borra al reprogramar.
- Identidad: OCOTE, constancia y claridad. Paleta completa y roles visuales canonicos en seccion 5 de la SDD; definida documentalmente, pendiente de tema custom Material y adopcion por graficas/Kanban/Timeline.
- Stack: Angular 18.2 SPA SCSS en raiz; Python 3.12/FastAPI/SQLAlchemy 2.0 futuros; desarrollo PG18.4 portable observado. Cliente local/contenedor o PG18 gestionado especificados, homologacion pendiente D06/D07.
- Seguridad: Argon2id, access/refresh JWT, rotacion/revocacion, token_version, roles admin/gerente/lider/colaborador y alcance validado en servidor.
- Dominio: fecha original inmutable, fecha vigente auditable, cierre UTC del servidor; etapas configurables separadas de puntualidad y avance.
- Datos: annual_plans conserva nombre tecnico, sin unicidad por anio; objectives tiene intervalo/horizonte propio contenido en padre. Fotos finales preservan contexto temporal; metricas usan fecha original y rango inclusivo, sin cambio oculto de denominador.
- Parametros: system_settings tipado y prioridades/cinco horizontes en BD; secretos en entorno/gestor; zona elegida al instalar y protegida tras uso. Formularios no editan roles/formulas como reglas arbitrarias.
- Permisos: C solo tareas asignadas/contexto minimo, sin agregados, exports ni evaluaciones. L solo departamento, solicitudes de fecha auditables y finales propias; aprobacion de fecha por persona A/G distinta del solicitante. Gerente no mueve tareas.
- Integraciones: REST interna/OpenAPI y exports JSON/CSV acotados; ERP/SSO/mensajeria/webhooks/IA/importacion masiva fuera de MVP, con puertas propias. No tokens humanos reutilizados como integracion.
- Actualizaciones: cada release requiere maintenance, respaldo automatico verificado, Alembic forward, seeds conservadores, integridad/revision/smoke y contingencia aprobada; no DDL manual ni migraciones al arrancar. Protocolo detallado en guia, aun no automatizado.
- Metodo: SDD antes de codigo; cada fase implementa criterios verificables y no cambia reglas silenciosamente.

### Estado de cierre y aprobacion

La base documental queda redactada y trazable, no aprobada en nombre de negocio/TI. F0 se mantiene cerrado documentalmente y ampliado con contexto operativo. Se autorizo esta habilitacion local, no implementar negocio ni declarar F1 completo. El backend de F1 requiere autorizacion explicita y puertas D01, D05, D06 y D07 que correspondan; D06 ya tiene modalidad de desarrollo confirmada, pero backup/restore y produccion siguen pendientes. Una decision abierta no se sustituye por una suposicion escondida en codigo.

## 2. Forma de ejecucion

Fases estrictamente secuenciales F0 -> F1 -> F2 -> F3 -> F4 -> F5 -> F6 -> F7. La dependencia significa que la DoD anterior esta satisfecha; referencias a requisitos de fases futuras no son prerrequisitos adicionales ni crean ciclos.

DoD comun de F1-F7: requisitos y contratos actualizados antes del codigo, pruebas enfocadas aprobadas, cambios revisados sin secretos, errores/permisos negativos cubiertos, instrucciones reproducibles y evidencia adjunta a la entrega. Fases con UI requieren build de produccion, teclado, contraste y revision responsive. Fases con persistencia requieren migraciones verificadas en PostgreSQL real. Ninguna fase se declara terminada por crear carpetas o compilar solamente.

### F0. Fundacion documental

Dependencia: ninguna. Alcance: documentacion fundacional; ampliacion con guia operativa e instrucciones agenticas sin modulos de negocio.

Entregables: cinco documentos normativos, README, AGENTS y adaptador; SDD/ER/contratos, permisos/parametros, evidencia/roadmap, D01-D08, entrega A/B e integraciones y trazabilidad. Sin codigo productivo ni nuevas utilidades en este cierre.

DoD: todos los modulos del MVP tienen criterios verificables, lenguaje y formulas unicos, entidades/relaciones documentadas y enlaces locales validos; ejemplos JSON parseables y paleta consistente. Validacion estructural no certifica runtime ni aprobacion de negocio. Estado al cierre de esta sesion: documentacion cerrada para revision; aplicacion no implementada.

### F1. Base tecnica, compatibilidad y portabilidad

Dependencia: F0. Puertas: autorizacion para base tecnica; D01 zona IANA; D05 privacidad/retencion y almacenamiento; D06 objetivos RPO/RTO/responsable (modalidad portable de desarrollo ya confirmada); D07 soporte Angular y compatibilidad de dependencias. Elegir gestor y lock Python, hardware/SO destino y propietario de operacion. Si Angular 18 no satisface politica de soporte, registrar excepcion temporal con fecha/responsable o aprobar cambio de stack y actualizar la SDD antes de implementar.

Entregables: backend/ tecnico, Python 3.12/lock, conexion exacta, health/revision, Alembic y roles runtime/migrador separados sin secretos. Primera revision tecnica incluye release_history sin dependencias de usuarios de negocio; tablas de identidad/configuracion F2, negocio F3/F5/F6, no crear todo el modelo por anticipado. Bitacora externa cubre migracion inicial fallida. Preparar herramienta/protocolo de release, firma/manifest y backup bloqueante. Prototipo de compatibilidad visual sin pantallas de negocio ni upgrades automaticos. Diseñar/probar conexion directa y pooling/TLS gestionado con instancia autorizada; si falta proveedor, dejar evidencia de ese gate abierta.

DoD: base reproducible, ready bloquea esquema incompatible, migracion tecnica desde cero/segundo upgrade no-op; backup bloqueante y restore aislado medidos, fallo mantiene mantenimiento/invariantes. release_history/reintentos y bitacora externa recuperables. Build/prototipo sin peers incompatibles. Contratos y evidencia de TLS/CA, roles/btree_gist, limite de conexiones y backup local/gestionado segun entorno aprobado; F7 homologa instalaciones completas, no se proclama soporte nube si no se probo.

Riesgo principal: version instalada no compatible o perdida del volumen. Mitigacion: lock y prueba minima ejecutable; restore real y datos fuera de Git.

### F2. Identidad, permisos y administracion

Dependencia: F1. D02/D04 confirmadas en la autorizacion F2 de seccion 8. La instalacion queda vacia deliberadamente; provision segura del primer admin y configuracion explicita del operador son necesarias antes de uso, no defaults de migracion. Revisar refresh/CSRF y credenciales, introducir nombre/zona RN-07.

Entregables: departments/users/audit_events/refresh_sessions, system_settings/priorities/horizon_types y etapas/aristas, migracion aditiva sin seeds segun autorizacion expresa; bootstrap admin de uso unico sin default, JWT/Argon2id/CSRF y politicas. RF-01/RF-02/RF-13 API; no tableros de negocio. Zona sin override env; probar proteccion desde F3 con primera tarea/evaluacion real.

DoD: ciclo sesion/CSRF/reuso/revocacion, carreras ultimo admin y 401/403/404; politicas positivas/negativas por modulo/proyeccion, no solo boton oculto. Parametros rechazan claves/tipos/limites invalidos y conflictos; procesos leen BD sin cache; cinco horizontes/normal/custom protegidos. Migracion/no-op no inventan ni pisan datos; bootstrap repetido no duplica/resetea admin. Workflow inicial/terminal y grafo validos al configurar atomicamente. Instalacion vacia reporta configuracion incompleta, no viola este contrato ni habilita F3.

Riesgo principal: permisos solo visuales o cookies vulnerables. Mitigacion: autorizacion central, pruebas negativas en servidor y HTTPS/origen/CSRF.

### F3. Nucleo de planes, ejecucion, fechas y auditoria

Dependencia: F2. Ejemplos D01, formulas del nucleo y cierre irreversible/fechas D04 ratificados por autorizacion F3 de seccion 9. D03/D08 gerenciales siguen F6. Configuracion explicita es requisito de uso, no datos que deban inventarse para pruebas aisladas. Sin reapertura fuera del MVP.

Entregables: annual_plans/objectives con FK horizonte/rangos, tasks con prioridad, subtasks/task_history/due_date_requests; period-changes y solicitudes/decisiones atomicas auditadas; RF-03/04/05/11/14 y RN-01..07. Probar duplicada pending, versiones obsoletas, autoaprobacion rechazada, contracciones y zona bloqueada tras uso. Foto final F6/evidencia F5: no habilitar reglas dependientes antes.

DoD: formulas con fixtures manuales; contencion plan/objetivo/tarea y cambios de periodo concurrentes probados, incluidos un dia y multiples anios. Originales/append-only protegidos; errores revierten todo; concurrencia cierre/subtarea/reprogramacion consistente. Cambios conservan historial/versiones; migraciones ensayadas sobre copia con datos, con backfill antes de endurecer constraints.

Riesgo principal: reprogramacion que maquille resultados. Mitigacion: original inmutable, dos puntualidades, cohorte por original y auditoria transaccional.

### F4. Sistema visual y flujos de gestion Angular

Dependencia: F3. Puerta: validar muestra visual accesible con negocio, licencia/autoalojamiento tipografico y mapeo publico Material 18.2 de roles secondary/tertiary.

Entregables: tokens/paletas M3, shell y sesion/refresh en memoria, formularios de administracion/parametros/catalogos, planes/objetivos/tareas/subtareas y solicitudes/decisiones de fecha. Menus/rutas/proyecciones exactamente SDD; UI de releases solo lectura sanitizada. Analitica/evaluaciones permanecen ocultas hasta F6. Sin nuevo tema/paleta elegida de cero.

DoD: color/typography/density del tema se compilan con APIs publicas, paleta de marca trazada a roles M3, WCAG 2.2 AA en combinaciones usadas, estados vacio/carga/error/conflicto y navegacion por teclado. E2E por rol de alta y ejecucion basica; pantallas a 360/768/1440 px y zoom 200% sin superposicion. Build respeta budgets o ajuste justificado aprobado.

Riesgo principal: asumir que un hex es una paleta Material o persistir tokens en navegador. Mitigacion: prototipo previo, matriz de roles y pruebas de sesion tras recarga y entre pestanas.

### F5. Kanban, Timeline y evidencias

Dependencia: F4. Puerta: D05 antimalware y retencion aprobados. Definir integracion de escaneo o aceptar formalmente controles compensatorios y riesgo antes de habilitar cargas; no declarar archivos seguros por verificar MIME solamente.

Entregables: carga/descarga privada de evidencia, RF-06/RF-07/RF-08; carriles configurables con paginacion por etapa, drag/drop y menu accesible, Timeline con baseline/actual/cierre, filtro compartido y comandos auditados. Reprogramar en formulario, no por drag de barras.

DoD: archivo ajeno/invalido/excesivo rechazado, lectura de evidencia requiere alcance; etapa que exige evidencia no se alcanza sin ella; conflicto 409 restaura tarjeta. Teclado equivalente al raton, filtros y fechas coinciden entre tabla/Kanban/Timeline; upload/BD manejan fallos y no dejan referencias rotas. Render comprobado en movil y escritorio.

Riesgo principal: diferencias de estado entre vistas y archivos maliciosos. Mitigacion: misma API y calculos, rollback visual, almacenamiento privado y puerta antimalware.

### F6. Analitica y evaluacion gerencial

Dependencia: F5. Puerta: ratificar D03/D08 con ejemplos de negocio y validar interpretacion de denominadores; definir calendario de evaluaciones y gerentes responsables.

Entregables: RF-09/RF-10/RF-15, analytics/ECharts con tema, tablas equivalentes; evaluations/evaluation_items con corte y final inmutable; exports JSON/CSV acotados/auditados segun guia 05, solo A/G/L autorizado. Sin tabla/job/exportacion publica ni integraciones externas.

DoD: fixtures/denominadores correctos, sin duplicacion por joins, no-data null; fotos y exclusiones bajo concurrencia, catalogos renombrados no alteran foto. C recibe 403 en analytics/evaluations/exports por URL/API, L nunca global ni drafts ajenos. Exports prueban cero/limite+1, inyeccion CSV, cancelacion/fallo/auditoria y corte consistente; etiquetas/tabla accesibles.

Riesgo principal: evaluar personas con datos incompletos o historicos moviles. Mitigacion: evaluacion departamental, corte/denominador visibles, baseline y foto inmutable sin score oculto.

### F7. Endurecimiento, piloto y entrega local/gestionada

Dependencia: F6. Puertas: responsable de operacion y seguridad, excepciones cerradas o formalmente aceptadas, soporte D07 resuelto, volumen y objetivos de rendimiento aprobados para hardware real.

Entregables: paquete firmado con SBOM/licencias/dependencias por plataforma, instalaciones A/B de guia 05 y manual de soporte, proxy TLS, respaldo/restore BD+evidencia y monitoreo. Homologar herramienta/runbook por cada revision origen, fallos/reintentos, seeds conservadores, history/fotos y contingencia/switchover; medir red/pool/failover/CA y salida del proveedor. Sin rollback destructivo tras nuevas escrituras ni anuncio de plataforma no ensayada.

DoD: recorrido de cada RF con evidencia, revision de vulnerabilidades de dependencias y aplicacion, pentests negativos de roles/uploads/tokens, restauracion dentro de RTO y perdida dentro de RPO acordados, medicion de p95 y carga aprobada, accesibilidad manual/automatizada, aprobacion de gerencia/TI y responsables capacitados. Ninguna excepcion critica de seguridad sin bloqueo de liberacion.

Riesgo principal: una demo funcional se confunda con operacion lista. Mitigacion: piloto, restauracion en host alterno, runbooks y responsables verificables.

## 3. Trazabilidad de implementacion y pruebas

| Requisito | Reglas principales     | Fase que lo entrega               | Evidencia minima                                                            |
| --------- | ---------------------- | --------------------------------- | --------------------------------------------------------------------------- |
| RF-01     | RN-01, RN-04, RN-05    | F2 API, F4 UI                     | Roles, unicidad, desactivacion y workflow valido                            |
| RF-02     | Seguridad arquitectura | F2, integracion F4                | Rotacion/reuso, CSRF, revocacion y acceso cruzado                           |
| RF-03     | RN-01, RN-02           | F3 API, F4 UI                     | Horizontes/rangos, cruce de anio, contencion y cambios de periodo auditados |
| RF-04     | RN-02, RN-03           | F3 API, F4 UI                     | 0/1/N subtareas y carrera cierre/alta                                       |
| RF-05     | RN-02, RN-05           | F3                                | Original/vigente, medianoche y auditoria                                    |
| RF-06     | RN-04, RN-05           | F5                                | Motivo/evidencia, alcance y fallos de archivo                               |
| RF-07     | RN-03, RN-04           | F5                                | Carriles, menu/drag, filtros y conflicto                                    |
| RF-08     | RN-02                  | F5                                | Barras, baseline/cierre y permisos                                          |
| RF-09     | RN-03, RN-06           | F6                                | Fixture de denominadores, sin datos y alcance                               |
| RF-10     | RN-06                  | F6                                | Foto sellada, cohorte y solapamientos                                       |
| RF-11     | RN-05                  | F3 y extensiones F5/F6            | Atomicidad, before/after y acceso a historia                                |
| RF-12     | Seccion 5 SDD          | F4-F6; gate F7                    | Teclado, contraste, lector y responsive                                     |
| RF-13     | RN-07, RN-05           | F2 API, F3 proteccion zona, F4 UI | Tipo/limites, dos procesos, FK/inactivos, seeds no destructivos             |
| RF-14     | RN-02, RN-05           | F3 API, F4 UI                     | Pending unica, decision distinta, carrera/rollback y original intacta       |
| RF-15     | RN-05, RN-06, guia 05  | F6; gate F7                       | Alcance, CSV seguro, limite/corte y fallos auditados                        |

## 4. Riesgos y decisiones pendientes de confirmacion

| Riesgo / decision                                                  | Responsable propuesto       | Puerta y mitigacion                                                                                                                   |
| ------------------------------------------------------------------ | --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| D01 Zona y horizontes configurables, sin ciclo anual rigido        | Gerencia + TI               | Flexibilidad adoptada; F1 confirma zona IANA; F3 valida ejemplos, contencion y cruces de anio                                         |
| D02 Un departamento/rol por usuario no cubra organigrama           | Gerencia + seguridad        | Confirmada para F2 local: un rol; departamento obligatorio L/C. No memberships implicitas; custodia del admin pendiente del operador  |
| D03 Pesos iguales sin criterio de calidad                          | Gerencia                    | F3; aceptar metricas separadas, no prometer score de productividad                                                                    |
| D04 Etapas/cierre y catalogos iniciales                            | Administrador de proceso    | Semanticas F2 confirmadas, sin seeds; operador elige etiquetas/posiciones/grafo. F3 ratifica cierre/solicitudes y F5 evidencia        |
| D05 Datos personales, evidencia y retencion                        | Seguridad + legal + TI      | F1 politica; F5 escaneo/compensaciones; minimizar datos y proteger descargas                                                          |
| D06 Desarrollo portable confirmado; A/B productivos pendientes     | TI/operaciones              | F1 SO/proveedor/region, roles/extension/TLS/red/pool, RPO/RTO y restore; F7 paquete/instalacion/upgrade/contingencia homologados      |
| D07 Soporte Angular 18 y compatibilidad ECharts 6 / ngx-echarts 18 | Lider tecnico + seguridad   | F1 y F7; Angular 18 es version historica al corte; verificar soporte oficial, no asumir parches vigentes; upgrade solo con aprobacion |
| D08 Evaluacion al snapshot_at y no reconstruccion al cierre        | Gerencia                    | F3; aprobar periodo, cohorte y fecha real de corte; validar de nuevo F6                                                               |
| Capacidad sin medicion                                             | Lider tecnico + operaciones | F1 dimensionar; F7 acordar usuarios concurrentes, tareas/anio, evidencia y p95 antes de prueba de carga                               |
| Respaldo incompleto o auditoria manipulable por operador           | Operaciones + seguridad     | F7; backup conjunto cifrado, restore probado y acceso privilegiado auditado                                                           |

No hay estimaciones de tiempo ni SLA de rendimiento inventados. La duracion por fase se acuerda despues de aprobar alcance y disponibilidad del equipo. RPO/RTO son ahora objetivos de diseno aprobados segun seccion 7, no SLA de produccion ni tiempos de recuperacion de un host demostrados.

## 5. Resumen ejecutivo y siguiente paso exacto

Fundacion documental 2.0 completa para revision: cinco documentos y tres entradas/instrucciones, 19 tablas objetivo (14 previas + system_settings, priorities, horizon_types, due_date_requests y release_history). Inventario/diccionarios completos en arquitectura; alembic_version tecnica no cuenta como tabla de dominio. F0 documental cerrado, D01-D08 no firmadas por este acto. F1-F7 siguen pendientes; no hay negocio, tema o instalador implementado.

Siguiente paso al cierre documental anterior (historico; sustituido por la evidencia de seccion 6): revisar/registrar decisiones y obtener autorizacion explicita F1, no escribir codigo aun. Primer paso tecnico condicionado a esa autorizacion y D01/D05/D06/D07: `bash scripts/init-dev.sh --check`; si detenido/base ausente y arranque local autorizado, init-dev y nuevo check, nunca ignorar error. Preparar Python 3.12/lock y backend/ tecnico FastAPI/SQLAlchemy 2.0/psycopg 3, roles runtime/migrador, conexion exacta, health/revision y Alembic tecnico con release_history; probar backup-upgrade-no-op-restore aislado. No crear las 19 tablas de golpe, componentes funcionales Angular ni routers/services de negocio de fases posteriores.

## 6. Ejecucion local de la base tecnica F1

### Alcance y estado del primer incremento (historico)

Autorizacion expresa del usuario para esta sesion: construir solo backend/ tecnico, roles separados, salud/revision y ensayo controlado de respaldo, upgrade, no-op y restauracion aislada. No autoriza F2 ni negocio. F1 tecnico local entregado; F1 integral permanece abierto por las puertas y comprobaciones ajenas a este alcance. SDD, reglas RN/RF, modelo objetivo y DoD anteriores permanecen intactos.

- [Backend y runbook](../backend/README.md): configuracion de entorno validada, SQLAlchemy sincrono/psycopg 3, unidad de trabajo, errores problem+json sanitizados con request_id, salud y Alembic. Dependencias reproducibles en pyproject.toml/requirements.lock con hashes; backend/.venv creado.
- Versiones realmente instaladas: Python 3.12.0 Windows x64, FastAPI 0.165.0, SQLAlchemy 2.0.58, psycopg 3.3.9, Alembic 1.20.1, Pydantic 2.14.4 y Uvicorn 0.54.0. No se actualizo Python, PostgreSQL, Node ni Angular.
- Solo public.alembic_version y public.release_history existen en la base objetivo; revision unica 20261124_0001. No users/system_settings/audit_events ni tablas de negocio. No seeds, bootstrap de usuarios, create_all, stamp, downgrade ni migracion automatica al arrancar.
- ocote_runtime: CONNECT, USAGE public y SELECT en las dos tablas tecnicas; sin DDL, TEMP, DML sobre bitacora ni pertenencia a ocote_migrador. ocote_migrador: CONNECT y USAGE/CREATE public, propietario de objetos creados por Alembic. Ambos sin SUPERUSER/CREATEDB/CREATEROLE/REPLICATION/BYPASSRLS; limite de conexiones local 8/3. No permisos DML genericos a futuras tablas.
- Credenciales nuevas aleatorias, distintas por rol; configuracion local backend/.env y artefactos privados ignorados por Git, con ACL de usuario. La API exige el DSN runtime y Alembic exige el DSN migrador. El superusuario solo se utilizo en aprovisionamiento y operaciones locales autorizadas, nunca como cuenta API.
- PostgreSQL permanece activo en 127.0.0.1:5432, cluster original mayor 18. OIDs finales: ocote=16384 y ocoteAppDatabase=16389, conservados durante el ensayo; catalogo legacy comparado sin cambios, sin leer sus registros de negocio. Cero bases temporales restantes. btree_gist 1.8 disponible, no instalado ni necesario para esta revision.

### Comandos y resultados reales

Comandos desde raiz en Git Bash; credencial administrativa solo temporal en entorno, nunca en los archivos nuevos. Los comandos de provision/ensayo no deben repetirse a ciegas sobre esta base ya inicializada.

| Comprobacion          | Ejecucion / resultado                                                                                                                                                                                                                                                                      |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Cluster antes/despues | `bash scripts/init-dev.sh --check` -> exit 0, PostgreSQL 18.4, base exacta; servidor ya activo, no se arranco ni detuvo                                                                                                                                                                    |
| Entorno Python        | `py -3.12 -m venv backend/.venv`; instalacion pip-tools 7.5.2; `python -m piptools compile --extra dev --generate-hashes --strip-extras --output-file backend/requirements.lock backend/pyproject.toml`; `python -m pip install --require-hashes -r backend/requirements.lock` -> exitosos |
| Roles                 | `backend/.venv/Scripts/python backend/tools/f1_local.py provision --execute` -> conexiones independientes verificadas y atributos elevados todos false                                                                                                                                     |
| Salud sin esquema     | GET /api/v1/health/ready con token de monitor -> 503 antes de la revision                                                                                                                                                                                                                  |
| Ensayo inicial        | `backend/.venv/Scripts/python backend/tools/f1_local.py rehearse --execute` -> backup previo/restore, upgrade y no-op exitosos; cierre bloqueado en comparacion de CHECK posterior, sin revertir esquema ni ocultar fallo                                                                  |
| Respaldo              | pg_dump -w -h 127.0.0.1 -p 5432 -U postgres -d ocoteAppDatabase --format=custom --file=destino-unico -> exit 0; cabecera PGDMP, tamano y SHA-256; pg_restore --list exit 0                                                                                                                 |
| Alembic               | Desde backend/: `python -m alembic upgrade head` inicial y segunda invocacion -> exit 0; revision 20261124_0001 y snapshot identico en segunda invocacion                                                                                                                                  |
| Reintento controlado  | `backend/.venv/Scripts/python backend/tools/f1_local.py retry-verification --execute` -> exit 0; nuevo backup/restore bloqueante, dos upgrades no-op, backup/restore posterior y limpieza                                                                                                  |
| Restauracion          | pg_restore -w -h 127.0.0.1 -p 5432 -U ocote_migrador -d base-temporal-unica --exit-on-error --no-owner --no-acl archivo.dump -> exit 0; verificacion de filas/revision, columnas, indices, restricciones/FK, triggers y funcion; fixtures invalidas revertidas                             |
| Suite final real      | `OCOTE_RUN_PG_TESTS=1 backend/.venv/Scripts/python -m pytest -q backend/tests` -> 31 passed; incluye 7 casos PostgreSQL y negativas de runtime; una advertencia de deprecacion TestClient/httpx, sin error                                                                                 |
| Herramientas          | `python -m ruff check backend` y `python -m pip check` -> sin errores/incompatibilidades declaradas; editor sin errores                                                                                                                                                                    |
| Revision final        | `python -m alembic -c backend/alembic.ini current` y `heads` -> 20261124_0001 (head), una sola head                                                                                                                                                                                        |
| HTTP real             | Uvicorn temporal en 127.0.0.1:8000: live 200, ready sin token 403, ready con token 200, request_id en cada respuesta; proceso API detenido despues del smoke                                                                                                                               |

Las invocaciones Python de instalacion/Alembic de la tabla utilizaron el ejecutable de backend/.venv; el runbook contiene rutas completas. No se ejecutaron los mocks de helpers ni build/tests Angular, porque esos archivos no se modificaron.

### Intentos, hashes y recuperacion

1. Intento 4c1f7c32-ccd4-4d8a-a9e2-d17ec71a6b14, request_id 46a3311e-fd34-4e1e-b074-be30201ef754. Inicio UTC 2026-11-25T02:05:41.430763Z. Respaldo virgen previo de 1992 bytes, SHA-256 670b91bccd227551bfdd2acc01c7bc927ee87c93d36aa8cd1865589cd705e680; restore verificado antes del DDL (0.395 s). Upgrade inicial y segundo no-op confirmados. Restore posterior completo, pero la comparacion textual de tres CHECK mostro casts ARRAY equivalentes descompilados de forma distinta por PG18. Mantencion preservada y destino temporal eliminado; no hubo apertura ni reset.
2. Se corrigio solo el comparador de la herramienta, NO la revision aplicada. Se comparan propiedades estructuradas del catalogo, datos/revision, columnas, indices, triggers y cuerpo de funcion; se ejercitan 17 INSERT invalidos y transiciones protegidas, todos revertidos, tanto en origen como en destino. No es una demostracion formal de equivalencia de todo SQL ni prueba de modulos futuros. El intento original se reconcilio como failed/RESTORE_COMPARISON_FAILED, version=2, conservando identidad/timestamps.
3. Reintento 1ec4dc50-0871-467a-aafb-db58a6c2f9ef, retry_of_id original, request_id 720e4f8d-3c5c-4da1-a9e1-e8afac3845d1. Final UTC 2026-11-25T02:08:26.355736Z; duracion 7.050 s. Respaldo previo 11082 bytes, SHA-256 4e850ba19a2ff15b3d260168bb8a97f6a494fa8b49bff1886bce2c82a7397029, restore 0.506 s. Respaldo posterior 11285 bytes, SHA-256 2b1262e184591f2796c72ec89011e8d26e97e41e1f92b979b4aff7047b62b8e4, restore 0.559 s. Termino succeeded/F1_RETRY_VERIFIED, version=2; dos invocaciones adicionales de upgrade no-op.

Bitacoras durables append-only del ensayo, dumps y manifests con hashes en los dos directorios locales ignorados database/backups/f1-<id-del-intento>/. Se creo y elimino tambien un destino de diagnostico; cinco bases temporales en total, cero al cierre. Ningun pg_restore apunto a ocoteAppDatabase ni a ocote, y nunca se uso --clean. Se mantuvo lock advisory de sesion en conexion directa durante cada ensayo/reintento. Los mocks prueban que fallo de backup bloquea Alembic; el fallo real de comparacion mantuvo mantenimiento y bitacora externa, y el reintento quedo enlazado.

Los manifests describen la instantanea de cada ensayo local, no un paquete firmado ni el hash del checkout final. El dump posterior captura el intento nuevo running; su resultado terminal posterior se conserva en bitacora externa y debe reconciliarse al restaurar ese dump, antes de reabrir. No se invento un restore que ya incluyera ese evento futuro. No se restauro sobre el origen ni se cambio data/, PG_VERSION, configuracion del cluster o la base legacy.

### Puertas y siguiente paso exacto

| Puerta | Estado real y limite                                                                                                                                                                                                                                                                                                                      |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| D01    | America/Mexico_City es supuesto explicitamente autorizado para configuracion/salud F1, pendiente de ratificacion gerencial; no se creo system_settings ni override runtime de datos operativos                                                                                                                                            |
| D05    | Privacidad, retencion, almacenamiento, cifrado/copia fuera del host y antimalware siguen pendientes; respaldos del ensayo local solo con ACL, no cifrados ni homologados para datos reales                                                                                                                                                |
| D06    | Roles, conexion exacta y recuperacion logica en otra base del mismo cluster Windows probados; no segundo host/cluster, proveedor, TLS/CA real, pool bajo carga, fallo de host, RPO/RTO o responsable formal aprobados. No homologacion de release/instalador/firma/PITR; Python 3.12.0 local no certifica politica de parches productivos |
| D07    | Angular 18 y compatibilidad Material/CDK/ECharts/vis-timeline no reevaluados ni actualizados, sin build/prototipo por exclusion expresa de esta sesion; no se aprueba soporte de seguridad                                                                                                                                                |

Preparacion hacia F2: ratificar D01/D05/D06/D07 y cerrar/aceptar formalmente las puertas F1 restantes; despues aprobar D02, D04 y custodia/bootstrap seguro del primer admin, y autorizar expresamente F2. Primer incremento F2: migracion propia para identidad/administracion (departments/users/audit_events/refresh_sessions, settings/catalogos/workflow), seeds conservadores, JWT/Argon2id/CSRF y politicas segun SDD; no planes, tareas o evaluaciones. Esta sesion no implementa ni autoriza ese incremento.

## 7. Cierre formal F1 local

Acta historica del 2026-11-24 local. Titular y responsable operativo: **LUIS ANGEL VALLEJO - DESARROLLADOR**. El usuario autorizo completar F1, ratifico decisiones y acepto expresamente los riesgos delimitados abajo. **F1 queda cerrado en Windows x64, PostgreSQL portable 18.4/loopback y datos sinteticos; no es una liberacion productiva ni homologacion nube/F7.** Secciones 1, 5 y 6 conservan evidencia anterior; seccion 8 registra el incremento posterior F2. En este cierre F1 no hubo cambios de dependencias, helpers previos, endpoints de negocio ni pantallas funcionales.

### Decisiones y excepciones expresas

| Decision    | Estado y condicion de cierre                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| D01         | America/Mexico_City ratificada como zona IANA oficial. ORGANIZATION_TIMEZONE sigue siendo solo bootstrap; no se creo system_settings ni override runtime. Ejemplos temporales de F3 pendientes.                                                                                                                                                                                                                                                                                                   |
| D05         | Base de privacidad, minimizacion, almacenamiento privado, cuarentena/escaneo fail-closed, conservacion y backup aprobada en [guia 05, seccion 3.1](05-paquetizacion-instalacion-y-actualizaciones.md#31-base-aprobada-de-privacidad-y-recuperacion-d05d06). Es diseno normativo, no implementacion F5 ni visto bueno legal/productivo.                                                                                                                                                            |
| D06         | RPO <=24 h/RTO <=4 h como objetivos de diseno; backup diario/por release, minimo 30 dias, restore mensual/por release. Responsable identificado. Excepcion expresa **sin sustituto hasta 2026-12-24**: si no esta disponible, se suspenden migraciones/restores. Designar/capacitar suplente independiente antes de vencer o de datos reales/produccion.                                                                                                                                          |
| D07 soporte | Angular 18 esta fuera de soporte, confirmado en [releases oficiales](https://angular.dev/reference/releases) y [compatibilidad historica](https://angular.dev/reference/versions). Excepcion expresa hasta **2026-12-24**, solo F1/F2 local y datos sinteticos, sin exposicion productiva ni red compartida. No afirmar soporte de seguridad vigente.                                                                                                                                             |
| D07 alertas | Tras informar el resultado npm, el titular acepto **separadamente** 61 alertas (2 criticas, 19 altas, 33 moderadas, 7 bajas) bajo la misma fecha/alcance local. Criticas transitivas: piscina y tar en herramientas CLI/build; hay altas directas en Angular. Sin entradas/plantillas/archivos no confiables, sin exposicion de dev servers ni instalacion de paquetes/artefactos no revisados. No se demostro explotabilidad ni se descarto exposicion; un build exitoso no remedia las alertas. |

Luis Angel es responsable del riesgo, seguimiento y salida de ambas excepciones. Antes del 2026-12-24 debe autorizarse/ejecutarse una migracion a Angular soportado con dependencias compatibles, tratar las alertas y repetir audit, peers, prototipo, pruebas y build; designar/capacitar suplente. La version destino se evalua en esa tarea, no se actualiza automaticamente ahora. Al vencer se bloquea continuar F1/F2 bajo estas excepciones hasta resolverlas o una nueva decision expresa; nunca habilitan datos reales/produccion. Vulnerabilidades nuevas o cambio de exposicion requieren reevaluacion, no quedan aceptados por anticipado. D02/D03/D04/D08 no se aprobaron con este acto.

### Entregables y Definition of Done

| Entregable / criterio F1                | Resultado verificable y limite                                                                                                                                                                                                                                                                                                                                  |
| --------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Backend reproducible                    | Confirmado: Python 3.12.0 Windows x64, pyproject/lock con hashes, FastAPI/SQLAlchemy/psycopg/Alembic; pip check limpio. Otros SO y nivel de parche productivo no homologados.                                                                                                                                                                                   |
| Conexion, roles y sesiones              | Confirmado: base exacta, runtime/migrador separados sin elevacion; pool local 3+0 por proceso, timeouts, unidad transaccional y cierre/rollback. Sin prueba de capacidad productiva.                                                                                                                                                                            |
| Health/revision/errores                 | Confirmado: live minimo, ready 403 sin token y 503 ante revision/BD/mantenimiento incompatibles; request_id y errores sanitizados. HTTP real de seccion 6 y pruebas actuales; no autenticacion RF-02.                                                                                                                                                           |
| Revision tecnica desde cero / no-op     | Confirmado historicamente desde vacio en seccion 6; current=head=20261124_0001. Dos no-op adicionales del cierre compararon snapshot completo sin alterar esquema ni las dos filas terminales. No se reescribio ni reaplico desde cero la revision sobre origen.                                                                                                |
| Backup previo bloqueante                | Confirmado: fallo de backup impide Alembic en pruebas; dump real con tamano/cabecera/hash/listado y restore validado antes de dos no-op. No copia off-host/cifrado/programacion implementados; prohibidos datos reales.                                                                                                                                         |
| Restore medido e invariantes            | Confirmado: destino temporal unico en el mismo cluster, revision/filas/catalogo/triggers y 17 inserts invalidos/transiciones protegidas con rollback; restore+verificacion 0.482 s. No demuestra recuperacion de host ni SLA/RPO de operacion.                                                                                                                  |
| Fallo/reintento/ledger                  | Confirmado: fallo inicial conservado failed, retry enlazado succeeded, version 2 ambos; journals externos durables. Cierre nuevo solo de verificacion, **sin mutar release_history**. Historia restaurada ya incluye ambos estados terminales.                                                                                                                  |
| Protocolo/herramienta/manifest          | Preparacion confirmada: herramienta local explicita, lock advisory persistente, mantenimiento, hash/manifest y bitacora. Protocolo cliente/firma definidos en guia 05; manifest del ensayo NO firmado, sin paquete distribuible ni ocote-admin. Firma/SBOM, actualizador cliente e instalaciones integrales pendientes F7; no se certifican como implementados. |
| Build/prototipo/peers                   | Confirmado: build produccion dentro de budgets, 6 pruebas ChromeHeadless, npm ls --all sin problemas. Fixture solo de pruebas: Material/CDK, ECharts real por ngx-echarts y Timeline con CSS; no tema OCOTE, accesibilidad/responsive ni UI F4-F6 homologados. Soporte/alertas bajo excepciones D07, no aprobacion de seguridad.                                |
| D01/D05/D06                             | Confirmadas decisiones de diseno y responsable; continuidad bajo excepcion. No hay configuracion de negocio ni evidencia privada real creada. No prometer retencion/escaneo/cifrado operativos por documentarlos.                                                                                                                                               |
| TLS/CA, btree_gist y entorno gestionado | Gate **abierto para nube/produccion**, no aplicable a la unica modalidad local aprobada: no proveedor/instancia autorizada. Perfil managed valida contrato verify-full/CA, no conexion TLS real. btree_gist 1.8 disponible, no instalado ni GiST de negocio probado; probar con fase/entorno autorizados. No rebajar controles de guia 05.                      |

### Comandos y evidencia del cierre

Desde raiz en Git Bash, sin regenerar locks ni repetir provision/rehearse sobre la base existente:

| Comando                                                                            | Resultado                                                                                                                                                                                        |
| ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `bash scripts/init-dev.sh --check`                                                 | Exit 0; PostgreSQL 18.4 y base exacta, servidor ya activo.                                                                                                                                       |
| `OCOTE_RUN_PG_TESTS=1 backend/.venv/Scripts/python -m pytest -q backend/tests`     | 33 passed, incluidos 7 casos PostgreSQL; warning TestClient/httpx conocido, no fallo.                                                                                                            |
| `backend/.venv/Scripts/python -m ruff check backend` / `-m pip check`              | Sin errores/incompatibilidades declaradas.                                                                                                                                                       |
| `backend/.venv/Scripts/python backend/tools/f1_local.py verify-existing --execute` | Exit 0, credencial administrativa solo en entorno privado. Backup/restore bloqueante, dos no-op, historia y catalogo legacy preservados, mantenimiento retirado solo por exito.                  |
| `backend/.venv/Scripts/python -m alembic -c backend/alembic.ini current` / `heads` | 20261124_0001 (head), una sola head.                                                                                                                                                             |
| `npm run build`                                                                    | Exit 0; inicial 302.19 kB, transferencia estimada 75.31 kB, sin superar budgets. Solo scaffold productivo; fixture no incluida en app servida.                                                   |
| `CHROME_BIN='<Chrome local>' npm test -- --watch=false --browsers=ChromeHeadless`  | 6 passed en Chrome 158: 3 scaffold + 3 prototipo; canvas ECharts no vacio, resize/dispose, Material/CDK y Timeline seleccion/ventana/CSS. Drag/drop probado por evento CDK, no gesto E2E humano. |
| `npm ls --all --json`                                                              | Cero problemas de peers/dependencias; Node 22.21.1/npm 10.9.4.                                                                                                                                   |
| `npm audit --json`                                                                 | 61 alertas; inventario/advisories consultados, sin audit fix ni cambios del lock. Excepcion expresa adicional D07, no remediacion.                                                               |

Versiones resueltas del prototipo: Angular core/Material/CDK 18.2.14, CLI 18.2.21, TypeScript 5.5.4, RxJS 7.8.2, ngx-echarts 18.0.0, ECharts 6.1.0, vis-timeline 8.5.6 y vis-data 8.0.6. ngx-echarts declara echarts >=5.0.0; la integracion real con ECharts 6 paso. package-lock.json se conserva con SHA-256 ed33229e23b14cbf548c7e53c7622f3483b8dee926426008fac5a06e023786e2. No se ejecutaron npm ci ni upgrades como parte del cierre. Los mocks de helpers anteriores no se reejecutaron porque sus implementaciones no cambiaron; no son prueba de negocio.

Verificacion de cierre **642b1122-bb0d-483e-8fd7-4ff309d09241**, request_id **188f86e8-9c68-4e74-9a8f-5ae5c60de18b**, final UTC **2026-11-25T02:31:01.661156Z**, total **5.085 s**. Evidencia privada ignorada: database/backups/f1-closure-642b1122-bb0d-483e-8fd7-4ff309d09241/ (journal, manifest y dump). closure.dump: **11307 bytes**, SHA-256 **c33d425c8017fae2e51539b3aef7ea210647f3e1b8df4675fb8cb39929ac1008**, snapshot estructurado **f87bcece0d5e9f63ee51627daa041e97ef24a987b4aa26f28512e881c53d5021**. artifact_sha256 **3caf35a1b74f2f85e9c7846f3f215f174419765e833220520866fcadd44bb03c** es el hash del inventario canonico de archivos del manifest, no del JSON completo, del checkout final ni de una release de cliente; sin firma.

Revision aplicada preservada byte a byte: SHA-256 **9ae3e2a4e570b89aa5296844949805001289dbb4889073b0f409ed26c8080bb6**. Comprobacion documental del cierre: 9 archivos, 114 referencias locales/anclas y 9 bloques JSON validos, fences balanceados e IDs conservados; git diff --check limpio y sin diagnosticos del editor en archivos tocados. Es validacion estructural, no prueba de diagramas renderizados ni cumplimiento semantico exhaustivo. Git no rastrea data/binarios/logs/dumps/.env/.venv; cambios ajenos preexistentes preservados, incluido scripts/db-start.test.cjs.

El destino ocote_f1_restore_ed913a74b9f4443696af67b0c708ab6c fue eliminado sin FORCE; cero temporales restantes. OIDs ocote=16384/ocoteAppDatabase=16389 y catalogo legacy preservados, sin leer filas de negocio legacy. En origen siguen solo alembic_version/release_history y las dos filas terminales de seccion 6; no se borraron ni reconciliaron de nuevo. PostgreSQL queda activo; no Uvicorn/dev server persistente. No initdb, reset, restore sobre origen, edicion de data/, seeds, nueva revision ni cambio de endpoints.

### Puerta de entrada F2

**Base lista para solicitar F2, no autorizacion de F2.** Antes de iniciarla: aprobar D02 (matriz de permisos/organigrama y responsables), D04 (catalogos y flujo inicial), definir identidad/custodio, entrega segura y recuperacion del primer admin sin credenciales por defecto, ratificar nombre organizacional y conservar zona D01 conforme RN-07; obtener autorizacion expresa F2 dentro de los limites temporales anteriores. D03/D08 y ejemplos temporales siguen sus puertas F3/F6.

Primer trabajo tras esas aprobaciones: especificar y crear revisiones F2 propias para identidad/administracion (departments/users/audit_events/refresh_sessions, system_settings/priorities/horizon_types y workflow), seeds conservadores y bootstrap de uso unico; despues sesion JWT/Argon2id/CSRF y politicas positivas/negativas. No editar la revision aplicada, crear todas las tablas objetivo ni iniciar planes/tareas/evaluaciones o pantallas funcionales por anticipado.

## 8. Identidad y administracion F2 local

### Autorizacion y estado

El titular autoriza expresamente implementar/verificar F2 local con datos sinteticos y confirma D02/D04: un rol por usuario, departamento obligatorio para lider/colaborador, etapas globales con inicial open sin requisitos y terminal completed unica, transiciones sin gerente y con admin. Sustituye la puerta F2 pendiente de seccion 7; no altera su evidencia ni autoriza F3-F7. Se mantienen responsable, restricciones y vencimiento 2026-12-24 de las excepciones.

**Base F2 implementada y verificada; puesta en uso pendiente de bootstrap/configuracion explicitos.** Por instruccion expresa no se inventaron ni sembraron usuarios, departamentos, etapas, aristas, prioridades, horizontes o parametros. No se genero identidad/password de un admin real ni se eligio un origen HTTPS en nombre del operador. La herramienta segura esta probada con identidades sinteticas exclusivamente en bases aisladas eliminadas al terminar. No pantallas Angular funcionales, planes/tareas/evaluaciones, exports ni cargas de archivos.

### Entregables y pruebas

| Superficie        | Implementacion y evidencia                                                                                                                                                                                                                                                                                                                                                                            |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Modelos/revision  | [Nueve modelos](../backend/app/models/identity.py) y [20261124_0002](../backend/alembic/versions/20261124_0002_identity.py), aditiva desde 0001, sin INSERT/seeds. Nueve tablas F2 mas release_history y alembic_version; CHECK/FK/UNIQUE, indices, triggers de identidad/version y auditoria append-only. Ambas revisiones aplicadas quedan inmutables.                                              |
| Sesion            | Argon2id 64 MiB/3 iteraciones/2 vias, rehash; RSA >=3072/RS256 con kid y claims fijados. Access 10 min, refresh absoluto 7 dias, solo hash de jti en BD. Cookie Secure/HttpOnly/SameSite Strict, origen HTTPS loopback exacto, CSRF ligado a familia/expiracion. Rotacion/reuso concurrente, revocacion persistida antes del 401, logout idempotente y cambio/reset de password probados.             |
| Permisos          | Usuario/rol/departamento/token_version/familia consultados en cada solicitud. Admin para CRUD/configuracion/auditoria/releases; catalogos minimos L solo departamento, C solo propio contexto, G lectura global. Denegacion antes de lookup administrativo, 401/403/404 sanitizados y sin hashes. Cambio rol/departamento/estado/password revoca sesiones; carrera ultimo admin deja exactamente uno. |
| Administracion    | Altas/PATCH con DTO allowlist, version y motivo; sin DELETE. Catalogos con codes estables, normal/custom protegidos, reordenamiento atomico, cuatro claves tipadas, grafo completo atomico con versionado y rollback. `/configuration-status` permite instalacion vacia y reporta incompleta; no crea datos. Lock advisory compartido/exclusivo y transaccion unica.                                  |
| Bootstrap         | [CLI](../backend/tools/bootstrap.py) crea claves privadas sin sobrescribir; bootstrap exige cero usuarios y lock exclusivo, captura password con getpass y audita. Repetir no crea/resetea identidades. Configuracion separada en backend/.local/auth.env ignorada; sin secretos en argumentos/SPA/logs.                                                                                              |
| Limites HTTP      | JSON <=1 MiB, 413/415/422, request_id/no-store/nosniff, 401 con WWW-Authenticate, 429 con Retry-After. Login/refresh limitados por cuenta y cliente en memoria acotada por proceso; no proteccion distribuida productiva.                                                                                                                                                                             |
| Herramienta local | [f2_local.py](../backend/tools/f2_local.py): lock de sesion/mantenimiento, cero sesiones ajenas, backup previo y restore bloqueantes, upgrade, no-op y restores posteriores; conserva historia/legacy. Fallo retiene mantenimiento y journal; si existe fila propia running intenta terminal failed sin modificar terminales. Sin reset, downgrade, stamp, create_all o restore sobre origen.         |

Dependencias nuevas revisadas y fijadas con hashes: argon2-cffi 25.1.0, PyJWT 2.15.1 y cryptography 50.0.2 (mas transitivas). Regeneracion con pip-tools sin upgrade global y con --allow-unsafe para incluir setuptools fijado. Angular/package-lock y revision F1 preservados; no audit fix ni cambio de stack.

| Gate ejecutado                                                                 | Resultado real                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `bash scripts/init-dev.sh --check` previo/posterior                            | Exit 0, PG18.4 y base exacta, servidor ya estaba activo y queda activo. Su mensaje heredado de siguiente paso F1 no gobierna la fase vigente.                                                                                                                                                                                                                                                                                          |
| `f2_local.py check-migration --execute`                                        | Migracion desde cero en base temporal unica, nueve tablas vacias y segundo upgrade no-op; destino eliminado.                                                                                                                                                                                                                                                                                                                           |
| `f2_local.py apply --execute`                                                  | Exit 0, backup/restore before, upgrade, segundo upgrade no-op, restore after y recorded; reapertura solo al terminar validaciones. No se repite sobre head0002.                                                                                                                                                                                                                                                                        |
| `OCOTE_RUN_PG_TESTS=1 backend/.venv/Scripts/python -m pytest -q backend/tests` | **58 passed**: 33 base F1 actualizados, 1 caso adicional de head obsoleta y 24 de identidad/administracion. Incluye PostgreSQL real aislado, carreras de refresh/ultimo admin, scopes/errores, no-defaults, bootstrap no repetible, reordenamiento/rollback, paginacion/proyeccion de auditoria/releases y backup fallido antes de Alembic. Una deprecacion TestClient/httpx conocida, sin cambiar dependencias solo para silenciarla. |
| `backend/.venv/Scripts/python -m pytest -q backend/tests` sin opt-in           | **33 passed, 25 skipped**; la suite ordinaria no conecta PostgreSQL ni crea fixtures de negocio en origen.                                                                                                                                                                                                                                                                                                                             |
| `python -m ruff check backend` / `python -m pip check`                         | Limpios, usando backend/.venv/Scripts/python.                                                                                                                                                                                                                                                                                                                                                                                          |
| Alembic `current` / `heads`                                                    | Ambos **20261124_0002 (head)**; head unica. Health ready positivo y negativos comprobados en suite.                                                                                                                                                                                                                                                                                                                                    |
| Inventario final de solo lectura                                               | Once tablas; cero filas en las nueve F2 (incluidas users/audit_events), tres releases terminales, cero temporales, maintenance ausente. ocote OID16384 y ocoteAppDatabase OID16389 conservados.                                                                                                                                                                                                                                        |
| Documentacion/integridad                                                       | 9 documentos, 141 referencias locales/anclas, 9 JSON validos, fences balanceados e IDs conservados; diff check limpio. Hashes F1/package-lock identicos al acta anterior; no secretos/claves/dumps/data/logs/venv en archivos rastreados o nuevos no ignorados. Frontend/helpers y herramientas F1 sin cambios.                                                                                                                        |

El editor no reporta errores en los archivos F2 tocados. Si reporta un diagnostico TS6 de rootDir en tsconfig.json, no modificado por esta tarea; no se corrigio ni se repitio build Angular por estar fuera de alcance. Las pruebas/build frontend de seccion 7 son historicas, no gates reejecutados de F2. La validacion documental es estructural, no prueba de diagramas renderizados ni de cobertura semantica completa.

### Evidencia de migracion y recuperacion

Intento **c7eb0899-dc10-41ec-b347-11bd84218652**, request_id **ea97b886-d16e-416f-a0a1-fa1028cc27fb**. Inicio UTC 2026-11-25T03:10:09.417876Z; fin 03:10:16.748611Z; **7.769 s**. Resultado release_history `succeeded/F2_LOCAL_VERIFIED`, version2. Las dos filas F1 terminales conservaron su identidad/resultado/version. No reescritura de historia ni lectura de registros de negocio legacy.

| Dump privado  | Bytes | SHA-256                                                          | Restore medido |
| ------------- | ----- | ---------------------------------------------------------------- | -------------- |
| before.dump   | 11307 | d821304dbb0a5f94964b616668e400e991629150054ce08583fcb655cceddcaf | 0.555 s        |
| after.dump    | 45945 | 8decd760df3389b7d1731bd228a1b9f7db955ff26dbd0933f6675c94beed2616 | 0.676 s        |
| recorded.dump | 46196 | 6311a3540070b23c187775f76684a5ee54612aac2a7a67249152e660501d5fd9 | 0.656 s        |

Dumps, manifests y journal fsync con ACL privada en database/backups/f2-c7eb0899-dc10-41ec-b347-11bd84218652/, ignorados por Git. SHA-256 de revision F2 aplicada: b14f3196c0572385d9af86cd451181b809933726cb89ce9915c3286df428006f. Restore siempre a destino unico del mismo cluster, --no-owner/--no-acl, sin --clean/FORCE ni sobrescribir origen/legacy. Se compararon datos/revision, columnas, propiedades de constraints, indices, triggers/funciones y probes F1 con rollback. `--no-acl` prueba recuperacion logica, no restauracion de grants; permisos runtime se verificaron aparte en suite. Los tiempos no son RTO/RPO productivos ni recuperacion de host.

recorded.dump contiene el intento running; el evento terminal posterior exige reconciliacion desde journal al restaurar antes de reabrir. Manifest es instantanea del ensayo local no firmada, no hash del checkout final: pruebas posteriores completaron contratos API/contingencia sin modificar revision aplicada ni repetir upgrade de origen. No paquete cliente/ocote-admin, cifrado/copia off-host, scheduler, TLS/proxy real, multiples workers, carga o homologacion nube.

### Retoma y puerta F3

Seguir [runbook de bootstrap](../backend/README.md#bootstrap-y-configuracion-f2): el operador elige origen HTTPS loopback y canal/custodia, inicializa claves sin sobrescribir y aporta nombre/email/password del primer admin directamente en terminal. Configura explicitamente nombre, zona oficial America/Mexico_City, limites, cinco horizontes, prioridad normal activa y grafo valido; verificar `/configuration-status`. No ejecutar seeds ni usar datos de pruebas en origen. Hasta entonces autenticacion no inicializada falla cerrada y configuracion esta incompleta por diseno.

**F3 no autorizado ni iniciado.** Antes de solicitarlo: resolver bootstrap/custodia/configuracion reales, registrar aceptacion de ejemplos temporales/D03/D08 y reglas de cierre/fecha D04 pendientes de negocio, revisar excepciones vigentes y obtener autorizacion expresa. RF-03..RF-15 de fases posteriores no se declaran implementados por estas pruebas; UI F4 y evidencia F5 siguen bloqueadas.

## 9. Nucleo operativo F3 local

Autorizacion expresa del titular del 2026-11-24: RF-03/04/05/11, solicitudes RF-14 y RN-01..06 aplicables al nucleo. Sustituye la puerta F3 anterior, no evidencia historica F1/F2. D01 America/Mexico_City y formulas/cierre irreversible ratificados; D03/D08 gerenciales siguen F6. F4-F7 no autorizados: sin UI, evidencia/Kanban/Timeline, analytics/evaluaciones/exports ni nube/produccion.

Se conservan responsable LUIS ANGEL VALLEJO - DESARROLLADOR, vencimiento 2026-12-24 y excepciones D06 sin suplente/D07 soporte Angular y 61 alertas separadas. Solo local/sintetico, sin red compartida ni entradas no confiables; sin responsable se suspenden migraciones/restores. No semillas/defaults ni datos reales autorizados por este desarrollo.

Implementacion: [revision0003](../backend/alembic/versions/20261124_0003_operations.py), [servicio](../backend/app/services/operations.py), [rutas](../backend/app/routers/operations.py), [pruebas](../backend/tests/test_operations.py) y [protocolo](../backend/tools/f3_local.py). Seis tablas annual_plans/objectives/tasks/subtasks/task_history/due_date_requests, fechas civiles ISO estrictas, UTC del servidor, originales/cierre protegidos, versiones e historia/decisiones atomicas. Scopes antes de filtros/agregacion/paginacion; C sin agregados, L departamento y G no mueve tareas. Evidencia requerida devuelve 422 hasta F5. Flush explicito y lock compartido de configuracion; filas departamento -> usuarios UUID ordenados -> plan -> objetivo -> tarea -> subtarea -> solicitud; administracion exclusiva.

Origen0002 ->0003 con migrador, lock persistente/mantenimiento/journal ACL privado. Before restaurado y migrado/no-op en UUID aislado antes de DDL origen; upgrade/no-op origen y cuatro restores. Intento e8ae650e-ed05-41fa-8cc6-0d206b7fed95, request_id349637c6-3382-4b9f-982b-6757a2f2cea9, succeeded/F3_LOCAL_VERIFIED version2. Inicio UTC2026-11-25T03:53:50.998863Z, evento final03:54:25.755377Z, 36.322 s. No repetir apply ni editar0003; SHA-256 c061c8aa372d34a881107bb37bb771d62a17db9e01bfc7d422c7c1f6e0775dc8.

| Dump privado  | Bytes | SHA-256                                                          | Restore |
| ------------- | ----- | ---------------------------------------------------------------- | ------- |
| before.dump   | 46190 | 23057f4a7d6072dd2ece4947ac12bcb6821e44208ccd2e37bb00e9cf47dff0f4 | 1.703 s |
| after.dump    | 82823 | 24b4327d4302b5d9236f1cb96c863531e3e8944d8e32184385705a32b962c70f | 2.020 s |
| recorded.dump | 83045 | 4d75dd296f27fb89c48235cb7b574e8b6802f74f471b7b9a93119e2f1bb0ac7b | 2.180 s |
| terminal.dump | 83034 | 288e3a21a894576ccfd4ed977cbd4b151950de642af02e239a5042659d6064d0 | 2.320 s |

Artefactos en database/backups/f3-e8ae650e-ed05-41fa-8cc6-0d206b7fed95/, ignorados/ACL privados. Prefijo temporal ocote_f2 reutilizado sin alterar helpers F1/F2; todos eliminados sin FORCE. Comparacion logica/estructural y grants runtime aparte: --no-acl no prueba recuperar ACL ni equivalencia formal de constraints. terminal incluye intento terminal; recorded contiene running y exige reconciliar journal. Manifest no firmado/instantanea, no checkout final, cifrado/copia off-host, recovery de host ni SLA.

Verificacion: **90 passed** con opt-in PostgreSQL; **46 passed/44 skipped** sin opt-in; Ruff format/check (31 archivos), pip check y diagnostico backend limpios. Preflight correcto, head0003 unica/17 tablas, cuatro releases terminales version2 y tres anteriores preservadas, OIDs ocote16384/ocoteAppDatabase16389 conservados, cero temporales/mantenimiento. PG ya activo y queda activo, sin API/dev server iniciado. Frontend/lock, scripts y herramientas F1/F2 intactos.

Cierre documental: nueve documentos/154 enlaces locales con anclas, fences balanceados/nueve bloques JSON validos, IDs RF/RN/D/F y paleta conservados,19 entidades ER objetivo. SHA-256 de las tres revisiones y package-lock verificados; diff sin errores de espacios y cero artefactos privados visibles para Git. Comprobaciones documentales sin reconectar BD; no prueban renderizado ni homologacion productiva.

Cobertura: 0/1/4 subtareas, progreso y pending_closure, medianoche/puntualidades, contencion/originales, scopes/errores/append-only, rollback historia/decision, migracion con datos F2 sinteticos preexistentes y fallos backup/restore bloqueantes. Carreras reales cierre/alta subtarea, cierre/aprobacion y periodo/alta tarea; promedio por tarea y filtros SQL. No SQLite ni fixtures en origen. Deprecacion TestClient/httpx y TS6 rootDir ajeno al cambio no remediados; sin build Angular repetido. Validacion documental estructural no prueba render ni cobertura semantica exhaustiva.

La migracion comprobo quince tablas F2/F3 vacias y no ejecuto bootstrap/seeds. Durante cierre se detecto bootstrap_admin del operador a UTC04:00:35.500686 (posterior al protocolo): auth.env presente, un usuario/un audit_event; no se modificaron ni revirtieron. Otras trece tablas F2/F3 vacias, incluidas las seis F3; settings/catalogos/workflow pendientes. terminal.dump no cubre esas escrituras posteriores.

Siguiente puerta F4: operador confirma custodia/origen HTTPS y bootstrap existente sin repetir/sobrescribir, completa configuracion explicita y verifica configuration-status segun [runbook](../backend/README.md#bootstrap-y-configuracion-f2). Requiere autorizacion expresa F4, muestra accesible con tokens OCOTE, licencia/autoalojamiento tipografico y mapeo publico Material18.2; no habilitar fases posteriores por anticipado.

## 10. Sistema visual y flujos Angular F4 local

Autorizacion expresa del titular2026-11-24: RF-01..05/RF-11 y RN-01..06 de interfaz, mas configuracion explicita/solicitudes sobre contratos F2/F3. F4 implementada y verificada tecnicamente local/sintetico; **aceptacion funcional del operador pendiente**, no cierre productivo ni permiso F5. Sustituye la puerta F4 anterior, no evidencias historicas. Sin seeds/defaults ni fixtures de negocio en origen. Conserva excepcion hasta2026-12-24 bajo LUIS ANGEL VALLEJO - DESARROLLADOR, sin renovacion automatica: D06 sin suplente y D07 soporte Angular/61 alertas separados (2criticas/19altas/33moderadas/7bajas). Solo loopback/sintetico, sin red compartida/entradas no confiables. F5-F7 no autorizados.

### Alcance entregado

- [Rutas lazy](../src/app/app.routes.ts), [shell](../src/app/shell.ts) y [sesion](../src/app/core/session.ts): login/perfil/password/logout/restore, access/CSRF solo memoria, refresh cookie Secure/HttpOnly/SameSite Strict/Path auth, Web Locks obligatorios entre pestanas, single-flight, BroadcastChannel de cierre. 401 un retry/segundo401 expira;409 no retry; logout503 conserva identidad/error. Sin credenciales/secretos en SPA/storage.
- [Administracion](../src/app/admin/admin.page.ts) y [grafo atomico](../src/app/admin/workflow.editor.ts): departamentos/usuarios/passwords, catalogos/cinco horizontes, parametros tipados, etapas/aristas y reordenamientos, versiones/motivos, auditoria/releases lectura. Instalacion vacia permanece vacia hasta decisiones explicitas del admin, no alta automatica al visitar.
- [Planes/objetivos](../src/app/operations/planning.page.ts), [tareas](../src/app/operations/tasks.page.ts), [detalle/subtareas/historia](../src/app/operations/task-detail.page.ts), [solicitudes](../src/app/operations/requests.page.ts): rangos inclusivos/cruces de anio, contencion servidor, originales visibles/inmutables, cambios auditados/versionados, cierres explicitos, progreso/puntualidad servidor y motivo. A/G planifican; A/L gestionan; G no transiciona; C solo asignadas/contexto minimo, sin planes/solicitudes/agregados. Sin DELETE.
- [Editor](../src/app/shared/editor.ts) con formularios reactivos: validacion civil ISO real, limites/enteros/motivo, departamento L/C requerido;409 conserva valores y bloquea hasta descarte/recarga explicitos;422 conserva formulario, errores sanitizados/referencia. [Presentacion](../src/app/shared/presentation.ts) distingue fecha civil de timestamps UTC mostrados en America/Mexico_City.
- [Tema](../src/styles.scss), [tokens](../src/_ocote-tokens.scss), [paletas](../src/_ocote-palettes.scss), marca y fuentes locales. Sin Kanban/Timeline/evidencia/analitica/evaluaciones/exports; etapas que exigen evidencia no se habilitan como si F5 existiera.

### Verificacion ejecutada

| Comprobacion                   | Resultado y alcance                                                                                                                                                                                                                                                                                                   |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| npm run build                  | Produccion exitosa, initial369.43kB/transfer94.73kB estimada, sin warning de budget; budgets/dependencias/lock sin cambios                                                                                                                                                                                            |
| ChromeHeadless158 Windows      | **49 passed**:3 raiz,3 compatibilidad F1,13 sesion,8 editor,22 vistas/roles/contratos/guardas F4. Ultimo ajuste solo Sass: compilacion Sass, build y radios computados8px posteriores correctos                                                                                                                       |
| Backend PostgreSQL opt-in      | **90 passed,1 warning conocido** TestClient/httpx;209.07s. F1 rollback y F2/F3 UUID aislados eliminados por suite; no fixtures de negocio en origen ni SQLite                                                                                                                                                         |
| Ruff / pip check               | All checks passed / No broken requirements found; codigo y lock Python sin cambios                                                                                                                                                                                                                                    |
| init-dev --check antes/despues | PG18.4 ya activo, identidad/base exactas y directorios correctos; no instala/migra/crea seeds ni arranca otro cluster                                                                                                                                                                                                 |
| Navegador HTTPS/proxy          | Salud200/CSRF sin cookie401 reales; AUTH_ORIGIN existente https://localhost:8443 preservado. Vistas autenticadas con interceptores sinteticos de navegador, no escrituras de negocio a API real                                                                                                                       |
| Roles/409 entre capas          | G sin mover etapa; L sin fecha directa; C sin planes/solicitudes/admin y URL plan denegada. 409 retuvo fecha/motivo, expected_version7, sin original en payload; Guardar bloqueado, detalle sensible oculto/request_id visible                                                                                        |
| Dos pestanas reales            | Web Locks disponibles, recarga concurrente con fixture produjo2 rotaciones adicionales y maximo1 refresh simultaneo; no tokens en localStorage/sessionStorage, cookie HttpOnly no visible por document.cookie                                                                                                         |
| Responsive/teclado             | Capturas/revision1440/768/360 de tareas/detalle/configuracion/dialogos; sin overflow de pagina, tablas con scroll contenido. Foco corregido sobre Material:3px azul/offset3px/halo blanco2px.25 Tab mantuvieron foco en grafo. Zoom CSS200% de configuracion sin overflow; no ensayo exhaustivo de zoom nativo/lector |
| Assets/contraste               | Marca no vacia, Source Sans3/Material Icons cargadas localmente; pares de texto/estado/foco >=4.5:1 segun matriz SDD. No auditoria WCAG exhaustiva ni prueba de todas las combinaciones posibles                                                                                                                      |
| Integridad                     | SHA-256 de0001/0002/0003 y package-lock identicos a actas; backend ejecutable/helpers/configuracion auth sin diff. Sin nuevas revisiones/provision/reset/restore origen ni cambios de legacy/releases historicas                                                                                                      |
| Documentacion                  | 9 fuentes sincronizadas,177 referencias locales/anclas,9 JSON,39 fences balanceados,19 entidades ER e IDs RF/RN/D/F conservados; git diff --check limpio. Validacion estructural basica, no AST/render Mermaid ni prueba semantica exhaustiva                                                                         |

Comandos frontend reproducibles en README; backend: OCOTE_RUN_PG_TESTS=1 con PGPASSWORD administrativo temporal del operador, pytest -q backend/tests, ruff check backend, pip check y preflight. No imprimir secretos ni introducirlos en SPA/agente. Helpers mock no repetidos porque no cambiaron. No audit npm ni upgrade: siguen61 alertas bajo excepcion, no remediadas por build.

### Material, fuentes y entorno

Schematic local @angular/material:m3-theme, light, primary#B85A1E/secondary y tertiary#2E5A44/neutral#5C534A. primary M3 tono40#9B4505, secondary/tertiary tono40#3B6750 y on-colors blancos; mapas completos secundarios anidados/publicos, no opcion inexistente color.secondary ni variables privadas. mat.core una vez, tipografia Source Sans3/densidad0, overrides publicos button/dialog container-shape8px comprobados. Tokens de marca permanecen exactos; matriz de contrastes en SDD5.

Source Sans3 VF Upright WOFF2 desde adobe-fonts/source-sans commit87b37a2daaed80fcb8e8ccb0085c4d72ddade12e, OFL1.1 en [licencia](../public/fonts/Source-Sans-LICENSE.md). MaterialIcons-Regular TTF desde google/material-design-icons commitd7a78a2ad434d5d38e1b8708c9dd9847cc3ada9b, Apache2.0 en [licencia](../public/fonts/Material-Icons-LICENSE). Descarga oficial fijada/firma de formato y texto de licencia comprobados; fuentes autoalojadas sin CDN runtime. Pine mark propio, no asset de negocio.

Servidor Angular iniciado por esta tarea solo en127.0.0.1:8443 con --ssl; abrir **https://localhost:8443/login**, origen exacto del operador. Bind localhost inicial soloIPv6 no conectaba; se sustituyo exclusivamente nuestro proceso por bindIPv4. API existente127.0.0.1:8000 y PostgreSQL se preservaron. [Proxy](../proxy.conf.json) mantiene Origin, /api a API loopback, logs silenciosos. Certificado autofirmado aceptado solo en sesion automatizada mediante CDP; no confianza del sistema ni TLS cliente/productivo homologado. Fixtures/rutas/cookie sintetica retirados; navegador final en login real, storage vacio. No se solicito/uso password del operador ni se altero su bootstrap/configuracion.

### Limites y siguiente puerta

Backend/migraciones/roles/protocolo de release F3 no cambiaron. Ultima observacion de datos de origen es seccion9; no se recontaron por documentacion ni se revirtieron escrituras del operador. Pruebas API aisladas y mocks UI no son un E2E autenticado con identidad/configuracion reales del operador. Pendientes: aceptar muestra/recorridos con su sesion, completar configuracion explicitamente y confirmar custodia. No certificar lector de pantalla, todos los navegadores, zoom nativo, accesibilidad integral, soporte Angular o seguridad productiva por estas pruebas.

**F5 bloqueado hasta nueva autorizacion expresa**, aceptacion funcional F4 y configuration-status completo. Antes de cargas: D05 privado/autorizado, PDF/PNG/JPEG max10MiB, cuarentena/antimalware mantenido fail-closed y pruebas; no activar evidencia por MIME solamente. D03/D08 siguen F6, paquete/instalacion/nube F7. Responsable/fecha de excepciones no cambian; sin suplente independiente antes del vencimiento o nueva decision expresa no hay renovacion automatica.

## 11. Kanban Timeline y evidencias F5 local

Autorizacion expresa del titular2026-11-24 para RF-06/RF-07/RF-08 y revision aditiva0004 con protocolo de release. **Implementada y verificada tecnicamente local/sintetico; cierre operativo pendiente**, no aceptacion/configuracion F4 ni scanner real presumidos. Sin seeds/defaults/identidades ni fixtures en origen. Responsable LUIS ANGEL VALLEJO - DESARROLLADOR, excepcion local/sintetica hasta2026-12-24 conservada. F6-F7 no autorizados; helpers/revisiones0001/0002/0003/legacy/releases historicas intactos. Sin DELETE de evidencia publicada segun RN-04/D05.

### Implementacion y ensayo

[Revision0004](../backend/alembic/versions/20261124_0004_evidence.py), [almacen/ClamAV](../backend/app/core/evidence.py), [servicio](../backend/app/services/evidence.py), [API](../backend/app/routers/execution.py), [pruebas](../backend/tests/test_execution.py), [protocoloF5](../backend/tools/f5_local.py), [Kanban/Timeline](../src/app/operations/execution.page.ts), [evidencias](../src/app/operations/evidence.ts) y [transicion compartida](../src/app/operations/transition.ts).

Kanban pagina cada carril activo/vacio con filtros y conteos de alcance previo; C solo propias, G sin mover/cargar. Drag y boton usan mismo comando versionado/motivo/IDs. No movimiento optimista: cancelacion/409 conserva tarjeta. Timeline readonly usa vis-timeline fuera de NgZone, fechas civiles inclusivas, baseline/cierre en zona BD, niveles por permiso, grupos y tabla equivalente; sin drag de fechas. Fuentes/activos/tokens OCOTE y dependencias conservados.

PDF/PNG/JPEG con limite BD y10MiB duro, MIME/extension/firma/hash; cuarentena privada fuera del checkout, ACL nativa Windows y rechazo de enlaces/junctions. Solo ClamAV limpio/fresco publica. Scanner sintetico inyectado en tests, nunca fallback runtime. Atomicidad fila/version/historia/auditoria con compensacion de archivo nuevo por rollback cierto; commit incierto exige reconciliacion del operador, sin job automatico ni purga. Descarga autorizada attachment/nosniff/no-store con integridad y solicitud auditada. ACL por PowerShell fallo con politica1260; se sustituyo por API nativa sin cambiar la politica ni relajar ACL. Prueba real Everyone rechazada en temporal privado.

Operador confirmo detener API/escritores tras detectar3 conexiones; herramienta exigio cero conexiones antes de comenzar. Origen0003 ->0004 con ocote_migrador, lock persistente/mantenimiento y journal ACL privado. Before restaurado/migrado/no-op en UUID aislado antes de DDL origen; upgrade/no-op origen; cuatro dumps/restores before/after/recorded/terminal y ensayo restaurado adicional (cinco restores). Intento **f81efebb-718d-4899-bfec-c34eca858caf**, request_id162e4de4-6dff-467d-ace6-fa36f98009c6, succeeded/F5_LOCAL_VERIFIED/version2. UTC2026-11-25T05:42:42.261693Z a05:43:02.157764Z;20.312s. No repetir apply sobre origen0004.

| Dump privado  | Bytes | SHA-256                                                          | Restore |
| ------------- | ----- | ---------------------------------------------------------------- | ------- |
| before.dump   | 85378 | 96526447b2121a31d10152acf087375cfa1699bd7551b13a1f55b6c9b8b80bd9 | 1.250s  |
| after.dump    | 91021 | 19fbde27af02cf11299d280e8a0567bc8eb25361b00737f318206da91373f0b2 | 1.581s  |
| recorded.dump | 91241 | e3fece68f12fcb12a625043db8ff118a2b6199cb0a7bcaa14a531bb9899c28e8 | 1.288s  |
| terminal.dump | 91232 | a0b7cf09d682194f3db5c82ea6a33d0c3cdec14e0ea178c4a5666f9a3350c2c9 | 1.491s  |

Artefactos en database/backups/f5-<attempt>/ ignorados, no publicados. Manifest es instantanea sin firma, no checkout final. Solo datos preexistentes preservados, sin evidencia publicada en origen; dump BD vacio de archivos **no prueba restore BD+evidencia operativa ni recuperacion de host/cifrado/off-host**. Cuatro releases anteriores se compararon sin cambio y nueva terminal capturada antes de reapertura. Head0004 unica/18 tablas/cinco releases terminales; seis F3/evidence_files vacias. Mantenimiento retirado solo tras exito; ocote/OIDs/roles preservados.

### Verificacion y limites

| Comprobacion        | Resultado                                                                                                                                                                                                                                                               |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PostgreSQL opt-in   | **105 passed**,146.69s;1 warning TestClient/httpx conocido. Fixtures F2/F3/F5 solo UUID eliminados; F1 rollback tecnico origen                                                                                                                                          |
| Sin opt-in          | **56 passed/49 skipped**,5.15s, sin conectar PG                                                                                                                                                                                                                         |
| Calidad             | Ruff/pip check limpios, sin instalar/actualizar dependencias                                                                                                                                                                                                            |
| Angular             | **59 ChromeHeadless passed**, build392.40kB inicial/98.05kB transferencia estimada; chunk lazy vistas639.74kB. Sin ampliar budgets; prueba de zona API Pacific/Auckland distinta del navegador                                                                          |
| Navegador sintetico | 1440/360: Kanban3 carriles con vacios, drag/motivo/cancelar, boton/evidencia/409 con motivo conservado y Guardar bloqueado; Timeline no vacio, baseline/cierre, zoom efectivo/tabla; archivos/nombres/hash en movil sin desbordamiento. Fuentes/imagen locales cargadas |
| Entorno real        | Preflight PG18.4/base exacta, ready/roles/head0004 siete pruebas positivas; API F5 en127.0.0.1:8000 tras parada confirmada, Angular HTTPS loopback8443/origen intacto                                                                                                   |

No raiz EVIDENCE_STORAGE_ROOT ni EVIDENCE_CLAMAV_PORT configurados en el entorno, ni instalacion/escaneo ClamAV reales ensayados. Cargas operativas deshabilitadas por servidor/UI; los tests identifican dobles sinteticos y no prueban motor real, definiciones, antimalware mantenido ni E2E autenticado con identidad/configuracion del operador. No nuevas entradas no confiables/datos reales bajo excepcion. No homologacion AA integral/lector/navegadores, TLS productivo, seguridad de dependencias ni SLA por pasar estas pruebas.

Siguiente puerta: operador completa configuracion existente sin overwrite, valida configuration-status, raiz privada externa/ACL/ClamAV mantenido y pruebas reales limpio/deteccion autorizada/caida/timeout/definiciones viejas/restore coherente; acepta F4/F5 con su propia sesion. Solo despues cerrar operativamente F5. **F6 requiere nueva autorizacion expresa y ratificacion D03/D08**; F7, exports/analytics/evaluacion/nube no implementados. D06 sin suplente y D07 separados conservan responsable/fecha2026-12-24 sin renovacion automatica.

## 12. Correccion frontend de administracion 2026-11-25

Correccion autorizada exclusivamente Angular/pruebas/documentacion tras F4/F5; no cambia reglas, fases ni actas anteriores. Backend y contratos consultados solo en lectura. Sin cambios en backend, migraciones0001..0004, helpers/scripts, lockfile o database; sin comandos de BD, seeds ni configuracion de negocio inventada. Conserva sesion/CSRF/roles, versiones y tema OCOTE; cierre operativo F5 y restricciones D06/D07 siguen pendientes en los terminos anteriores.

### Causas y correcciones

- El track anidado de administracion usaba `row['id'] ?? row['key']`, susceptible al temporal indefinido de Angular18 reportado como tmp_18_0. Se reemplaza por una funcion pura de clave estable. Auditoria AST TypeScript/Angular de los25 archivos de src/app:16 plantillas y29 bucles, incluidos anidados; restantes tracks directos o referencias estables de FormGroup, sin coalescencia/encadenamiento opcional/condicionales en track.
- El input con `[type]` dinamico no seleccionaba NumberValueAccessor: al escribir un entero, el formulario podia conservar un string y rechazarlo. Rama estatica `type="number"`, enteros seguros/normalizacion estricta y payload numerico compartidos con el editor de grafo; sin truncar decimales ni adivinar separadores locales. Se valida entrada DOM real, cero, strings enteros, limites, decimales y valores ambiguos.
- Tras crear un ajuste, la clave seleccionada podia permanecer aunque desapareciera de las opciones. Se limpia solo esa seleccion al recargar y se bloquea Crear durante la recarga; no se elige otra clave por defecto. Los cuatro ajustes tienen campos visibles: nombre texto1..160, zona IANA texto1..100 sin opcion fija/preseleccion, evidencia entero1..10485760 y exportacion entero1..10000. RN-07/409 de zona usada siguen siendo autoridad del servidor.
- Reglas locales de etapas/transiciones alineadas al contrato: inicial abierta/activa sin requisitos, terminal activa sin salidas, roles validos/no duplicados/admin en arista activa, extremos distintos/activos cuando corresponde. Grafo completo verifica unicidad, inicial/terminal y caminos a terminal; preserva semanticas inmutables y expected_version. El servidor sigue resolviendo alcance, ocupacion, unicidad concurrente y conflictos.
- Cada apertura de Editor/WorkflowEditor crea controles/estado propios. Pruebas con MatDialog real verifican contenido completo tras cancelar/guardar/409 y descarte/recarga, sin borrar datos al recibir409 ni compartir filas canceladas. Las confirmaciones intencionalmente sin campos (completar subtarea/transicion sin requisitos) muestran contexto de la tarea/accion en lugar de un cuerpo vacio.

### Archivos y verificacion

[Administracion](../src/app/admin/admin.page.ts), [grafo](../src/app/admin/workflow.editor.ts), [editor compartido](../src/app/shared/editor.ts), [detalle de tarea](../src/app/operations/task-detail.page.ts), [transicion](../src/app/operations/transition.ts), [pruebas de vistas](../src/app/f4.spec.ts) y [pruebas del editor](../src/app/shared/editor.spec.ts); esta adenda es el unico cambio documental y no reescribe los resultados historicos.

| Comprobacion        | Resultado                                                                                                                                                                                   |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Build AOT           | npm run build correcto,392.40kB inicial/98.05kB transferencia estimada; admin lazy25.02kB. Sin ampliar budgets ni modificar dependencias                                                    |
| ChromeHeadless      | **80/80 passed**, incluidas21 regresiones adicionales; entradas DOM/payload, cuatro ajustes/versiones, grafo/reglas y reaperturas reales                                                    |
| Navegador sintetico | Cuatro ajustes creados/cancelados/reabiertos, limites y position de prioridades/horizontes enviados como number; sin ReferenceError. Modal IANA visible a360px sin desbordamiento de pagina |
| Alcance             | git diff --check limpio; diff de backend/scripts/package-lock/database vacio. Sin limpieza manual de .angular/cache necesaria                                                               |

Navegador con API interceptada, datos sinteticos y sin escrituras a la API real; no demuestra aceptacion/E2E contra configuracion del operador. Rutas mock e identidad sintetica retiradas, pagina devuelta a https://localhost:8443/login. No se conecto/arranco/verifico BD por esta tarea frontend. No se repiten ni se atribuyen pruebas backend a este incremento. La siguiente puerta operativa F5 sigue siendo la de seccion11, sin autorizacion F6/F7 implicita.

## 13. Estabilizacion CRUD y consultas F1-F5 2026-11-25

Incremento autorizado full-stack sobre las operaciones disponibles; no inicia F6/F7 ni cambia las decisiones de retencion. Se conserva la seccion12 como evidencia historica independiente. Sin seeds/defaults/configuracion de negocio en origen, nuevas dependencias, migraciones de origen ni cambios a revisiones0001..0004, scripts, helpers f1_local..f3_local, lockfile o database. El unico ajuste de produccion backend es validacion de entrada, sin DDL ni cambio de roles.

### Hallazgos y cambios

- El consumidor de transiciones descartaba las etapas de `/catalogs/workflow` porque exigia `is_active`, campo no devuelto por esa proyeccion ya filtrada. Ahora acepta ausencia del indicador y sigue descartando un falso explicito; conserva aristas autorizadas, requisitos y version.
- El editor compartido impide precargar `reason`, valida texto tras trim y envia el motivo actual (10..2000), sin tocar contrasenas ni convertir fechas invalidas. Datos vigentes permanecen al editar. Pruebas distinguen motivo de creacion, modificacion y decision; 409 conserva contenido y bloquea reenvio.
- Administracion incorpora consulta de detalle fresco para recursos mutables y activacion/desactivacion explicita, confirmada y motivada con PATCH/version. Solo envia campos admitidos por cada DTO. Filas protegidas no ofrecen esa accion; dependencias y concurrencia siguen resolviendose en servidor, sin bajas en cascada.
- Crear una etapa abre el grafo atomico, tanto con instalacion vacia como existente. No inventa inicial/terminal/aristas/roles ni permite persistir una inicial activa aislada. Codigos/nombres/motivo se normalizan; semanticas existentes/versiones se conservan. La edicion individual permitida sigue disponible.
- `position` se acota a INTEGER PostgreSQL 0..2147483647 en DTO compartido, editor de catalogos, reordenamiento y grafo; evita overflow500 y devuelve422. Se rechazan enteros ambiguos, posiciones repetidas segun comando y grafo invalido, sin migracion.
- Cambios de periodo conservan visible el horizonte actual aunque este inactivo, sin ofrecerlo como default de alta. Una solicitud autorizada permanece visible si falla la consulta secundaria de tarea/subtarea; aprobar sigue bloqueado sin contexto. Evidencias limpian errores transitorios al reconsultar, pero conservan el bloqueo409 incluso si falla una descarga/recarga posterior.

### Matriz de acciones disponibles

| Recurso                         | Alta y consulta                                                                  | Modificacion y motivo                                                                                                      | Baja segura / limites                                                                                                              |
| ------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Departamentos / usuarios        | Alta explicita, listado, detalle actualizado                                     | PATCH con datos vigentes, motivo nuevo y expected_version; password por endpoint especifico                                | Desactivar/reactivar con confirmacion; usuarios activos/objetivos/tareas abiertas y ultimo admin protegidos por servidor           |
| Etapas / transiciones           | Grafo atomico sin precarga; listado/detalle                                      | Campos permitidos o grafo completo versionado; motivo actual                                                               | Desactivar solo si grafo/dependencias lo permiten; inicial/terminal/etapa ocupada protegidas, sin omitir filas existentes          |
| Prioridades / horizontes        | Alta explicita y consulta; solo cinco codes de horizonte                         | Nombre/orden/actividad con motivo/version; reordenamiento atomico                                                          | Desactivar/reactivar, nunca normal/custom ni renombrar code; referencias previas conservadas                                       |
| Parametros                      | Cuatro claves explicitas tipadas, listado/detalle                                | Valor y motivo actual/version; zona bloqueada tras uso                                                                     | Sin DELETE ni desactivacion; sin secretos/claves libres                                                                            |
| Planes / objetivos              | Crear/listar/detalle segun rol y alcance                                         | Datos ordinarios segun DTO; periodos con motivo/version, fechas contenidas y originales preservados                        | Plan cierra por comando validado; sin DELETE de plan/objetivo ni cascada                                                           |
| Tareas / subtareas              | Alta, listado/detalle e historia segun alcance                                   | Edicion, programacion, reasignacion, fechas, etapa/cierre segun contrato; motivo solo cuando el comando lo admite/requiere | Sin DELETE; completadas de solo lectura. Confirmar comando recarga detalle/contexto; historia se vuelve a consultar explicitamente |
| Solicitudes de fecha            | Alta desde recurso, listado/detalle, motivo original readonly                    | Aprobar/rechazar/cancelar con motivo nuevo/version; no autoaprobacion                                                      | Cancelacion conserva solicitud y decision; estados terminales inmutables                                                           |
| Evidencia                       | Consulta/descarga privada y carga solo con almacenamiento/antivirus configurados | Version y reglas del servidor; IDs de la misma tarea                                                                       | Sin DELETE de publicado; 409 exige descartar archivo y recargar tarea                                                              |
| Historia / auditoria / releases | Consultas y proyecciones permitidas por alcance                                  | Solo lectura, sin editar motivos pasados                                                                                   | Sin baja ni purga por UI/API                                                                                                       |

### Archivos y evidencia reproducible

Backend: [DTO](../backend/app/schemas/identity.py) y [pruebas de identidad](../backend/tests/test_identity.py). Frontend: [administracion](../src/app/admin/admin.page.ts), [grafo](../src/app/admin/workflow.editor.ts), [editor](../src/app/shared/editor.ts), [planificacion](../src/app/operations/planning.page.ts), [solicitudes](../src/app/operations/requests.page.ts), [evidencias](../src/app/operations/evidence.ts), [transicion](../src/app/operations/transition.ts), [pruebas de vistas](../src/app/f4.spec.ts) y [pruebas del editor](../src/app/shared/editor.spec.ts). Contrato aclarado en [SDD](01-spec-driven-development.md).

| Comprobacion ejecutada                                         | Resultado                                                                                                                                                                                                                                                                   |
| -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `bash scripts/init-dev.sh --check`                             | PG18.4 ya en ejecucion, identidad/base exacta verificadas; no se arranco/detuvo ni migro origen                                                                                                                                                                             |
| `npm run build`                                                | AOT correcto,392.40kB inicial/98.05kB transferencia estimada; admin lazy27.38kB. Sin cambios de budgets/dependencias                                                                                                                                                        |
| ChromeHeadless suite completa                                  | **103/103 passed**;71 vistas/13 editor y resto de sesion/configuracion. Incluye payloads, refrescos, grafo vacio/existente, motivo nuevo, dependencias409 y consultas fallidas                                                                                              |
| `pytest -q backend/tests` sin opt-in                           | **57 passed / 50 skipped**,5.20s; no conexion PG                                                                                                                                                                                                                            |
| PostgreSQL opt-in test_identity/test_operations/test_execution | **62 passed**,144.70s, bases UUID aisladas eliminadas por fixtures. No se repitieron los siete casos tecnicos F1 de test_postgres sobre origen ni se atribuye suite completa PG a esta tarea                                                                                |
| Caso API nuevo focal                                           | Inicial activa aislada409/ninguna fila; grafo completo201; dependencia de departamento409 con problem+json/request_id/version intacta; baja logica tras desactivar usuario; FK conservada, DELETE405, overflow422 y motivos separados en auditoria                          |
| Ruff / pip check                                               | Limpios, sin instalar/actualizar paquetes; un warning TestClient/httpx conocido en pytest, sin remediacion de dependencias implicita                                                                                                                                        |
| Navegador sintetico                                            | Grafo sin filas/motivo y guardado bloqueado; detalle fresco; desactivacion409 con mensaje seguro/request_id, motivo conservado y reenvio bloqueado. Capturas escritorio y360px CSS, modal sin desbordamiento; API totalmente interceptada, sin escrituras de negocio reales |

Validacion documental: enlaces/anclas locales, fences, JSON normativo, IDs y preservacion del contenido historico; `git diff --check` limpio y paths protegidos sin diff. El visor al150% requirio medir `innerWidth` para verificar360px CSS; excepcion temporal del certificado autofirmado solo en la pagina de prueba loopback, sin cambios a TLS/AUTH_ORIGIN/Secure. Pagina temporal cerrada, sin identidad ni rutas sinteticas persistentes. Los avisos HMR del visor no se presentan como prueba de E2E.

Origen no migrado ni recontado por este incremento: ultima observacion de head0004/18 tablas/cinco releases/bootstrap en seccion11, no cifras recertificadas. Pruebas aisladas/mocks no sustituyen aceptacion con sesion/configuracion del operador, permisos productivos, antivirus real ni homologacion integral. Se mantienen pendientes la aceptacion/configuracion F4/F5 y ensayo privado de almacenamiento/ClamAV/restore. F6 requiere autorizacion nueva/D03/D08; D06/D07 y vencimiento2026-12-24 no cambian.

## 14. Separacion de etapas y transiciones y secretos exactos 2026-11-25

Nueva correccion autorizada tras revision del titular en https://localhost:8443. **Sustituye el encaminamiento de altas de etapas a grafo atomico descrito en seccion13**, no reescribe sus resultados historicos. Se separan construccion administrativa y validez operativa sin semillas ni DDL. Continuan bloqueados F6-F7, aceptacion operativa F4/F5 y almacenamiento/ClamAV real pendientes; no cambia D01 ni excepciones D06/D07.

### Causas raiz y correcciones

1. **Acoplamiento UI:** Crear en Etapas llamaba a `workflow()` y abria WorkflowEditor con etapas/aristas juntas. Se retira esa derivacion: Editor recibe solo campos de StageCreate y envia POST `/workflow-stages`. Transiciones conserva su Editor y endpoint propios; el boton/editor atomico queda exclusivamente en Configuracion, tambien protegido ante llamada directa desde otro apartado.
2. **Validacion global durante construccion:** create_record/update_record exigian terminal y caminos en cada fila. Era imposible crear la inicial sola y despues completar el flujo sin el modal mezclado. La validacion administrativa permite incompletitud solo mientras no existen tareas/evaluaciones; conserva reglas locales, unicidad/FK y restricciones inicial/terminal. La inicial debe ser open/activa/sin motivo ni evidencia exigidos. Estado/operacion y POST `/workflow` siguen estrictos; tras uso tampoco se permite dejar un grafo invalido. No se habilita negocio con catalogo parcial.
3. **Secretos recortados por backend:** Command.str_strip_whitespace afectaba SecretStr. El caso real detecto que una password sin sus espacios extremos tambien autenticaba. ExactSecret envuelve el valor antes de esa normalizacion, reutilizado en alta/login/password actual/nueva/reset; conserva longitudes y tipos. Repetir el caso demuestra que solo autentica el secreto exacto. No se alteran hashes existentes, bootstrap, claves ni sesiones por una migracion.
4. **Validaciones administrativas tardias:** el checkbox podia enviar normal/custom inactivos y provocar409 evitable; ahora el formulario muestra la regla y bloquea ese envio, manteniendo proteccion del servidor. Ordenar un catalogo vacio abria un comando sin posiciones que no podia cumplir el DTO: boton deshabilitado y metodo sin apertura/POST en ese caso. Sin defaults activos ni filas automaticas.

### Revision por modulo

| Modulo                   | Resultado y cobertura                                                                                                                                                                                                                                        |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Departamentos            | Conserva alta explicita, consulta fresca, PATCH/version/motivo y baja logica; pruebas de reapertura/cancelacion/guardado/conflicto y dependencia con usuario activo. Sin nueva regla de dominio                                                              |
| Usuarios                 | Departamento requerido L/C, nombre/correo normalizados y password intacta; alta/login/edicion/reset reales en UUID. Edicion ordinaria no presenta password ni motivo pasado; reset vacio y separado; revocacion/ultimo admin siguen protegidos               |
| Etapas                   | Alta individual sin transiciones, inicial aislada201, sin requisitos inconsistentes. Grafo incompleto se guarda antes del uso y no habilita operaciones; lectura/edicion/baja mantienen versiones y retencion                                                |
| Transiciones             | Solo origen/destino/roles/activo/motivo; consulta etapas ya existentes. Aristas distintas, sin salida terminal, roles validos con admin en activa, extremos activos. Alta201, baja/reactivacion antes del uso, desfase409 y configuracion actualizada        |
| Prioridades              | Posicion numerica estricta0..2147483647, normal activa exigida local/servidor, sin reordenar vacio; se conservan detalle/PATCH/baja no protegida                                                                                                             |
| Horizontes               | Mismo rango entero; opciones exactas annual/semiannual/quarterly/monthly/custom, custom activa; sin precarga/renombrar codes y sin reordenar vacio                                                                                                           |
| Parametros/configuracion | Inputs visibles y obligatorios: nombre1..160, IANA1..100 con America/Mexico_City oficial, evidencia1..10485760 y exportacion1..10000 enteros. Entrada DOM real y limites comprobados; cuatro claves explicitas, sin valores por defecto ni cambio de zona BD |

Motivo de cada comando permanece vacio al abrir edicion/reset/decision; datos vigentes se conservan e historia es readonly. 422 conserva formulario y permite correccion/reintento; 409 conserva contenido y exige descarte/recarga antes de reenviar. Mensajes sanitizados con request_id, sin SQL/passwords. No DELETE de dominio, cascadas ni modificacion de historia.

### Archivos del incremento

Produccion: [administracion UI](../src/app/admin/admin.page.ts), [DTO/secretos](../backend/app/schemas/identity.py), [validacion administrativa](../backend/app/services/administration.py). Pruebas: [vistas/componentes](../src/app/f4.spec.ts), [editor](../src/app/shared/editor.spec.ts), [identidad/API](../backend/tests/test_identity.py). Contratos/runbook: [SDD](01-spec-driven-development.md), [arquitectura](02-arquitectura.md), [backend](../backend/README.md) y esta adenda. Cambios del incremento anterior se preservan sin limpieza ajena.

### Verificaciones ejecutadas

| Gate / caso                                                    | Resultado                                                                                                                                                                                                                                                                                   |
| -------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `bash scripts/init-dev.sh --check`                             | PG18.4 ya activo,127.0.0.1:5432/ocoteAppDatabase exacta; sin arranque/reset/migracion/seeds                                                                                                                                                                                                 |
| `npm run build`                                                | AOT correcto,392.40kB inicial/98.05kB transferencia estimada; admin lazy27.66kB. Sin dependencias ni budgets modificados                                                                                                                                                                    |
| ChromeHeadless completo                                        | **118/118 passed**;86 vistas/13 editor y19 restantes;15 casos mas que seccion13. Incluye siete reaperturas reales, primera inicial sin aristas, limites/campos, password exacta y422/409                                                                                                    |
| Backend completo sin opt-in                                    | **65 passed/51 skipped**,5.41s; sin conexion PG                                                                                                                                                                                                                                             |
| PostgreSQL opt-in test_identity/test_operations/test_execution | **71 passed**,126.73s; UUID aislados eliminados por fixtures. No se ejecutan siete casos F1 tecnicos sobre origen ni se atribuye suite completa PG                                                                                                                                          |
| API incremental                                                | Inicial/terminal individuales201 con transiciones vacias y workflow_valid=false; inicial con evidencia422, duplicado409 sin nuevas filas; arista201 completa el grafo; baja/reactivacion/version obsoleta cubiertas                                                                         |
| Barrera operativa                                              | Con cuatro settings/cinco horizontes/normal ya completos, arista desactivada deja complete/workflow_valid=false y alta de plan409 sin fila; reactivar permite201. Unit tests verifican estrictez despues de tareas y de evaluaciones                                                        |
| Secretos                                                       | Cinco campos DTO conservan espacios/tipos/limites y repr oculta; API alta/login/edicion/reset autentica valor exacto y rechaza variante recortada; auditoria sin passwords/hashes                                                                                                           |
| Ruff / pip check                                               | Correctos, sin instalar paquetes. Un warning TestClient/httpx conocido en pytest. Diagnostico Jasmine del proyecto inferido del editor no se confunde con fallo del runner real; no cambios a tsconfig ni dependencias                                                                      |
| Navegador                                                      | API interceptada, identidad sintetica solo en memoria: POST de inicial individual con position numero0/sin aristas, lista recargada y nuevo modal completo/vacio; Transiciones solo sus propios campos. Capturas1440x1000/360x800 CSS, sin desbordamiento de pagina/modal, scroll contenido |

API de desarrollo reiniciada con autorizacion expresa del titular tras identificar listener Uvicorn exacto: PID anterior13884/nuevo14696, solo127.0.0.1:8000, comando del runbook sin access-log. Salud publica devuelve alive; config/claves/origen/Secure y datos se conservan. No se detuvo PostgreSQL ni se ejecutaron scripts de migracion/backup/restores sobre origen. Cambios de desarrollo no equivalen a release cliente homologada: guia05 seccion7 y aprobacion operativa siguen obligatorias para entrega.

Rutas de navegador retiradas e identidad sintetica descartada mediante navegacion completa a about:blank; excepcion temporal del certificado autofirmado desactivada. No se usaron credenciales del operador ni se crearon fixtures en origen. Lecturas publicas health/live no validan por si mismas la configuracion de negocio; pruebas API reales fueron exclusivamente aisladas. Avisos HMR del visor y limite de certificado local no implican alterar TLS ni validar todos los navegadores/AA.

Listo para probar con sesion propia en https://localhost:8443: Etapas -> crear inicial open/activa sin requisitos -> crear terminal/otras etapas -> Transiciones -> conectar caminos -> Configuracion -> verificar estado completo tras completar catalogos/ajustes explicitos. Si ya hay tareas/evaluaciones, cambios que rompan el grafo siguen rechazados y deben prepararse completos desde Configuracion. Hashes historicos ya recortados no son recuperables automaticamente; solo usar valor efectivo/restablecimiento autorizado. Cierre operativo F5/ClamAV real y aceptacion siguen pendientes; F6-F7 no autorizados.

## 15. Diagnostico de habilitacion operativa 2026-11-25

Revision full-stack F1-F5 autorizada, sin F6/F7. Checkout inicialmente limpio. `init-dev.sh --check` confirma PG18.4 ya activo y base exacta. Lectura consistente REPEATABLE READ/READ ONLY con `ocote_runtime` y lock compartido: head20261124_0004, cuatro claves presentes, cinco horizontes activos, normal activa y America/Mexico_City en BD. Cero planes/objetivos/tareas/subtareas/solicitudes al diagnosticar; no se captura identidad, nombre de organizacion ni secretos en esta evidencia.

**Causa exacta:** inicial open activa/sin requisitos, planeacion open activa y completo completed activa; unica arista inicial -> planeacion, activa/solo admin. Falta un camino desde inicial/planeacion hasta completo: evaluador devuelve409 WORKFLOW_HAS_NO_TERMINAL_PATH. No faltan parametros/horizontes/prioridad ni una terminal activa. El titular decide expresamente **no modificar configuracion desde el agente y completar el grafo por UI**; por tanto la operacion permanece cerrada hasta esa captura. No afirmar habilitacion ni aceptacion funcional real por las pruebas.

**Correccion:** configuration-status agrega workflow_error con el codigo del validador o null, sin alterar complete, validacion ni permisos. Administracion reutiliza mensajes seguros y ofrece enlaces a Etapas/Transiciones. Los comandos conservan problem+json/request_id y no saltan requisitos. Sin DDL, seeds, migraciones de origen, cambios de roles/secretos, dependencias, scripts, helpers historicos, lockfile ni ediciones de database/. Las cuatro revisiones aplicadas permanecen inmutables. Access/CSRF solo memoria, origen HTTPS y America/Mexico_City preservados.

### Verificaciones Y Limites

- Backend sin opt-in: **68 passed/51 skipped**. Backend completo con PostgreSQL autorizado: **119 passed**,143.93s; un warning conocido TestClient/httpx. Bases UUID aisladas eliminadas por fixtures; roles runtime/migrador separados. Incluye ensayos aislados existentes de migracion/no-op/restauracion; no es una release ni ensayo de backup/restore aplicado a origen.
- Regresion API: con parametros/horizontes/normal completos y arista desactivada, workflow_error especifico/alta409, application/problem+json, request_id UUID igual a cabecera y ningun plan creado. Reactivacion explicita/versionada permite estado completo y alta201. Unit tests cubren grafo valido, incompleto y sin camino.
- Angular completo: **140/140 ChromeHeadless**, incluido diagnostico que desaparece tras recarga valida; Kanban conserva tarjeta/motivo nuevo/version/referencia ante409/422/403 y bloquea reenvio409. Contratos existentes verifican periodos entre anios/horizontes, fechas originales, subtareas, solicitudes y rol/alcance. Build391.46kB inicial/97.81kB transferencia estimada, sin ampliar budgets. Ruff/pip check correctos.
- La suite existente verifica alta/consulta/edicion/activacion/cierre y contraccion de periodos; contencion objetivo/plan/departamento; originales e historia atomicos; avance/subtareas/carreras; aristas/evidencia/version; Kanban/Timeline por alcance; solicitudes pendientes/unicas/decision distinta del solicitante. No se agregaron funciones ni reglas F6/F7 ni se reescribieron modulos sin un defecto reproducible.
- Reinicio de API de desarrollo expresamente autorizado: listener14696 detenido, nuevo Uvicorn24612 en127.0.0.1:8000, comando del runbook sin access-log. Salud publica200/alive; configuration-status anonimo401 con request_id coherente. PostgreSQL no se reinicio. No homologacion de release cliente: protocolo guia05 seccion7 sigue obligatorio para entrega.
- Lectura final READ ONLY con runtime: misma head0004, tres etapas/una arista y cero planes/objetivos/tareas/subtareas/solicitudes; complete=false con workflow_error=WORKFLOW_HAS_NO_TERMINAL_PATH. Configuracion capturada preservada, sin atribuirse una habilitacion aun pendiente del titular.
- Limite visual de esta ejecucion: Angular HTTPS responde200 en8443, pero dos navegaciones de la pagina de prueba del visor integrado agotaron timeout antes de cargar el documento; no se obtuvieron capturas nuevas ni se afirma comprobacion visual/responsiva o E2E real actual. API interceptada solo en pagina de prueba, sin credenciales del operador; rutas retiradas, navegacion a about:blank y excepcion temporal del certificado autofirmado desactivada. No se reinicio Angular ni se cambio TLS/origen/Secure para sortearlo.

### Aceptacion Pendiente Del Titular

En https://localhost:8443, Transiciones -> completar el camino planeacion -> completo con los roles y motivo decididos -> Configuracion -> Recargar -> verificar complete=true. Si se eligieran otros caminos, todas las etapas activas igualmente deben alcanzar la unica terminal. No reinsertar catalogos, sobrescribir bootstrap ni desactivar reglas para pasar la puerta.

Despues: crear plan borrador con rango incluso cruzando anio -> objetivo con departamento y fechas contenidas -> activar plan -> crear tarea con responsable del departamento -> agregar/completar subtareas -> comprobar avance y comparar original/vigente en detalle/Kanban/Timeline. Editar/solicitar/decidir con motivos nuevos; probar dos sesiones para409 y solicitante distinto de aprobador. Gerente no mueve tareas; colaborador solo asignadas y sin planificacion/solicitudes administrativas. Esta aceptacion real no fue ejecutada por el agente ni se crearon fixtures en origen.

**Barrera independiente:** completo exige motivo y evidencia. Almacenamiento/ClamAV reales siguen pendientes segun runbook, por lo que su cierre permanece fail-closed; completar el grafo no constituye configuracion de antivirus ni autoriza omitir evidencia. F5 conserva cierre operativo pendiente y excepciones vigentes; F6/F7 no iniciados.

## 16. Paginacion de tablas y evidencia explicita (2026-11-25)

**Alcance:** mejora frontend F4/F5 autorizada, local/sintetica, sin backend nuevo. El titular reporta haber completado el grafo y estar conforme con Planes/Objetivos/Timeline salvo paginacion; este incremento no reconsulta ni modifica esa configuracion y no reescribe el diagnostico historico de la seccion 15. F5 sigue con cierre operativo pendiente; F6/F7 bloqueados.

### Cambios Y Decisiones

- Todas las tablas usan cinco filas iniciales y selector 5/10/20/50: recursos administrativos, planes, objetivos, tareas, solicitudes de fecha, subtareas y tabla de Timeline. [Pager/Pagination](../src/app/shared/pager.ts) comparte controles Material etiquetados, tooltips, anuncio de pagina y adaptacion movil. Primera/anterior/siguiente usan cursores del servidor y un historial local; cambiar tamano/filtros reinicia la pagina, conserva los filtros y no inventa totales. No se agregaron tablas, endpoints ni parametros de negocio.
- Las subtareas reemplazan la pagina visible en lugar de acumularla, sin mutar version/avance/tarea. Los catalogos para selectores, configuracion atomica y reordenamiento siguen cargandose completos con Api.all; el limite visual no recorta opciones ni items de comandos. Timeline mantiene grafico/tabla sobre la misma pagina. Historia y evidencia mantienen sus listas existentes.
- [Transiciones](../src/app/operations/transition.ts) selecciona evidencias ya adjuntas/verificadas de esa tarea, incluidas paginas posteriores. Si no existen, explica la causa y remite al detalle para adjuntar. Si uploads_configured=false, explica almacenamiento privado y/o ClamAV pendientes; no demuestra estado sanitario del scanner. El selector sigue obligatorio y Guardar permanece deshabilitado sin evidencia, incluso con motivo valido. No hay omision del requisito, carga desde ese selector ni configuracion tecnica inventada.
- **Avance por etapas evaluado y no implementado:** RN-03 sigue siendo autoridad: sin subtareas 0/100 segun cierre; con subtareas completadas/total. Tener todas completas produce 100% con cierre explicito pendiente cuando corresponda. La posicion visual no representa trabajo en grafos con saltos, ramas o retornos; no se mezcla con avance ni puntualidad ni se introduce un porcentaje alternativo silencioso. Cambiar esa metrica requiere decision normativa expresa.
- **Kanban preservado:** carriles, arrastre/boton, limite25, grafo, roles/alcance y validaciones de destino sin cambios. No se exige minimo cinco etapas: inicial abierta y terminal completada distintas, con caminos validos, son el minimo estructural de dos; no una configuracion creada por el agente. Sin reglas adicionales para Planes/Objetivos/Timeline.

### Archivos Y Verificaciones

- Implementacion: [admin.page.ts](../src/app/admin/admin.page.ts), [planning.page.ts](../src/app/operations/planning.page.ts), [tasks.page.ts](../src/app/operations/tasks.page.ts), [requests.page.ts](../src/app/operations/requests.page.ts), [execution.page.ts](../src/app/operations/execution.page.ts), [task-detail.page.ts](../src/app/operations/task-detail.page.ts), [transition.ts](../src/app/operations/transition.ts) y [pager.ts](../src/app/shared/pager.ts). Pruebas: [f4.spec.ts](../src/app/f4.spec.ts) y [pager.spec.ts](../src/app/shared/pager.spec.ts). Contratos/arquitectura y entrada actualizados en SDD, arquitectura y README.
- **154/154 ChromeHeadless** en suite completa, de ellos 115 focalizados de vistas/paginador. Casos nuevos: cinco filas iniciales; limites 5/10/20/50 enviados; siguiente/anterior y reinicio tras cambiar tamano conservando filtros; subtareas sin acumulacion ni cambio de tarea/version/avance; evidencia vacia con y sin configuracion; evidencia disponible en paginas posteriores. Los controles compartidos verifican etiquetas, eventos y bloqueo durante carga.
- **npm run build correcto**, AOT, inicial391.46kB/97.81kB transferencia estimada; execution639.73kB, sin ampliar budgets, dependencias ni lockfile. Diagnosticos de editor del paginador/pruebas/transicion/detalle sin errores. No se requieren pruebas backend nuevas porque no cambia ese codigo ni su contrato.
- **bash scripts/init-dev.sh --check correcto:** PostgreSQL18.4/ocoteAppDatabase ya activos. Sin arranque, reinicio, migracion, seeds, cambios de datos ni lectura de configuracion de negocio durante este incremento; se deja activo. API y Angular existentes tampoco se reiniciaron. Head/revisiones aplicadas, scripts, legacy, database/ y bootstrap sin ediciones.
- **Revision sintetica ChromeHeadless a 1280x900 y 360x900 CSS:** siete familias de tablas en cada tamano (14 recorridos), cinco filas iniciales, opciones 5/10/20/50 y siguiente/cambio a diez con vuelta a pagina1. Sin desbordamiento horizontal del documento; tablas anchas conservan scroll interno. Capturas del paginador y modal de evidencia revisadas en ambos tamanos, sin solapamientos; modal movil dentro del viewport (x6.91..338.09). Motivo valido mas evidencia vacia mantiene Guardar deshabilitado y no genera comandos, incluso al enviar el formulario. Sin excepciones de aplicacion en los recorridos exitosos.
- Limite de herramientas: el visor integrado agoto timeout antes de cargar; se limpio su pagina/rutas y excepcion temporal de certificado. Alternativa verificada con ChromeHeadless/perfil temporal separado y API completamente interceptada, sin identidad del operador ni escrituras de dominio; navegador/perfil eliminados. Dos intentos del script de comprobacion necesitaron corregir respuestas sinteticas/selector DOM, no la aplicacion; el recorrido final paso. Capturas generadas fuera del checkout, no son datos ni fixtures de origen.
- Documentacion: cuatro archivos verificados, 144 enlaces/anclas locales y ocho bloques JSON correctos, fences balanceados e IDs RF/RN/D/F preservados; git diff --check correcto. Estas comprobaciones estructurales no sustituyen ejecucion, render ni aceptacion funcional.
- America/Mexico_City, tokens OCOTE, acceso/CSRF solo memoria, cookies Secure, Web Locks, versiones/409, autorizacion servidor, formulas, originales y requisitos de cierre preservados. La revision visual/sintetica no homologa accesibilidad completa, antivirus real, E2E operativo ni produccion; no remedia D07 ni habilita F6/F7.

### Aceptacion Local Pendiente

En https://localhost:8443, con la sesion/alcance propios: abrir cada tabla, comprobar cinco filas iniciales y elegir 10/20/50/5; navegar siguiente/anterior/primera con suficientes registros y verificar reinicio tras cambiar tamano/filtros. En detalle, paginar subtareas sin cambiar el avance. En Timeline, comprobar correspondencia entre tabla y grafico de la pagina; Kanban debe conservar su operacion actual.

Probar Cambiar etapa hacia un destino que exija evidencia: sin adjuntos debe explicar la ausencia y mantener el envio bloqueado; sin configuracion tecnica, tambien debe explicar almacenamiento/ClamAV. Tras configuracion real autorizada, adjuntar archivo limpio desde detalle, recargar y seleccionarlo en la transicion, preservando motivo/version y requisitos de cierre. Esa aceptacion y ensayo real D05 siguen pendientes del operador; no desactivar evidencia ni alterar el grafo para sortearlos.

## 17. Analitica evaluaciones y exports F6 local (2026-11-25)

### Autorizacion Y Limites

El titular ratifica D03/D08/RN-06 sin cambios: evaluacion departamental, pesos iguales, sin ranking/nota compuesta, cohorte por original_due_date inclusiva, calendario manual y admin/gerente responsable de cada operacion. Ejemplo4 tareas/2 cerradas/1 originalmente puntual:50% cierre/25% puntualidad base. Corte real al generar, no reconstruccion al fin de periodo. Finalizacion recalcula y sella, exige periodo concluido, conclusion10..4000 y cohorte no vacia. Lider lee solo sus finales departamentales; colaborador sin analitica/evaluaciones/exports.

Autoriza F6 local/sintetico pese a cierre operativo F5 pendiente y extiende expresamente D06 sin suplente y las dos excepciones D07 (soporte Angular18/61 alertas npm), hasta2026-12-24, mismo responsable LUIS ANGEL VALLEJO - DESARROLLADOR; sin renovacion automatica. Solo loopback/sintetico, no red compartida, entradas no confiables, datos reales, produccion/nube. F7 y almacenamiento/ClamAV reales pospuestos/bloqueados; cargas siguen fail-closed. No se configura ni sobrescribe bootstrap/custodia/grafo/identidad.

### Implementacion

- Backend: [calculos/alcance](../backend/app/services/analytics.py), [lifecycle/fotos](../backend/app/services/evaluations.py), [exports](../backend/app/services/exports.py), [rutas](../backend/app/routers/analytics.py), [DTO](../backend/app/schemas/analytics.py), [modelos](../backend/app/models/evaluations.py), [revision0005](../backend/alembic/versions/20261125_0005_evaluations.py) y [tests](../backend/tests/test_analytics.py). Integracion en [main](../backend/app/main.py), [unidad de trabajo](../backend/app/services/identity.py), [plan/contencion](../backend/app/services/operations.py), [permisos auth](../backend/app/routers/auth.py). Pruebas existentes ajustadas en [foundation](../backend/tests/test_foundation.py), [operations](../backend/tests/test_operations.py) y [postgres](../backend/tests/test_postgres.py); el ensayo historico F5 apunta a0004, no head flotante.
- Analitica: alcance antes de agregar/limitar, denominador completo, progreso RN-03 exacto, dos puntualidades, retrasos/reprogramaciones y cambios de fecha incluso al volver al original. Meses YYYY-MM, vacios null, cruces/leap day; maximos10000 tareas/1200 meses,413 sin truncar. Cada peticion tiene su snapshot REPEATABLE READ; no unica transaccion distribuida entre endpoints.
- Draft con foto persistida, recalc explicito, finalize con expected_version/summary, exclusion GiST de periodos solapados e inmutabilidad final/items reforzada por triggers/privilegios. Contraccion de plan protege periodos de evaluaciones. Sin seeds, defaults de periodos/evaluadores, DELETE ni reabrir finales.
- Exports JSON/CSV autenticados/materializados, export_max_rows+1/16MiB/limiter10-cuenta/50-cliente por minuto/proceso. CSV neutraliza formulas tras blancos/controles, conserva quoting/contexto/conclusion/metrics congelados. Auditoria separada requested/prepared/failed/denied sin contenido; fallo de auditoria bloquea respuesta. Prepared no certifica recepcion; transaccion cerrada antes del envio, fallo de transporte independiente.
- Angular: [analitica](../src/app/operations/analytics.page.ts), [evaluaciones](../src/app/operations/evaluations.page.ts), [descarga](../src/app/shared/export-menu.ts), [API Blob](../src/app/core/api.ts), [mensajes](../src/app/core/problem.ts), [presentacion](../src/app/shared/presentation.ts), [rutas](../src/app/app.routes.ts), [shell](../src/app/shell.ts) y [tests F6](../src/app/f6.spec.ts)/[navegacion F4](../src/app/f4.spec.ts). ECharts lazy y tokens existentes, filtros, cortes/denominador, tablas equivalentes5/10/20/50, detalle de foto/capturados y acciones solo por permiso. Sesion/locks/Secure/Origin intactos, autoridad de servidor y409 conserva/bloquea hasta descarte/recarga.

### Release Y Datos Preservados

[Herramienta F6](../backend/tools/f6_local.py) separada, invocacion explicita via PYTHONPATH=backend/python -m tools.f6_local; artefactos externos privados en LOCALAPPDATA/OCOTE/f6-evidence/f6-0b6b137b-42f0-4ac7-91d8-3fdc743d4ab2. No edita scripts/helpers F1-F3 ni revisiones0001..0004. Precheck PG correcto, API conocida detenida sin tocar PG/Angular. Preflight inicial rechazo falta de CREATE, sin maintenance/DDL; el titular autorizo despues concesion temporal solo al migrador en esta base para btree_gist. Grant/revoke registrados19:08:39.770..19:08:40.575 UTC; revocado/comprobado antes de backups posteriores. Migracion como migrador, nunca superusuario runtime. No DDL manual de tablas.

Intento0b6b137b-42f0-4ac7-91d8-3fdc743d4ab2, request_id6a0622f6-7c67-4bdd-844f-e285221df13b, release0.6.0/F6_LOCAL_VERIFIED/version2/succeeded,28.872s. Head20261125_0005,20 tablas contando Alembic/19 de dominio y seis releases terminales (cinco succeeded/una failed historica). Hash artefacto0d64f8f1e4a14af1286ead2049d02a737a6795f857677173b92fd5e5dab0e667; manifest928851ad158169e4f217521c06e0f20ce3f397b8af4cdc2f08163d1d5284e609. Instantanea tecnica sin firma, no hash del checkout final ni paquete cliente.

| Backup   | Bytes  | SHA-256                                                          | Restore aislado |
| -------- | ------ | ---------------------------------------------------------------- | --------------- |
| before   | 106547 | e22bfdde7988c1910c54eb4d5051361ea1d4e654c1d7ecce07b0fc050882f093 | 2.174s          |
| after    | 120765 | 23de3a604cdb0b31c0aef8d4766a000f9db833dd8f6f2684b2ecbc2ade3082bc | 2.207s          |
| recorded | 120988 | 7cebb23fc92ba99008864bcffb3172cd0582ecd16a2073130deb0f29d00934e5 | 1.876s          |
| terminal | 120976 | 34108e21142f5047c3ce8aca7f745afea25862c6fb8b9b1ce5916980c6293ab5 | 1.725s          |

Cinco restores contando ensayo adicional before->upgrade/no-op antes de origen; upgrade/no-op origen con snapshots identicos y grants runtime minimos. before/after/recorded/terminal comparan estructura/filas y contratos de ledger; --no-acl no homologa recuperacion de grants cliente. Catalogo/OIDs legacy ocote, datos/configuracion/bootstrap y cinco releases previas preservados. Inventario final de solo lectura:1 plan/1 objetivo/2 tareas/3 subtareas/9 historias previas,0 solicitudes/evidencias/evaluaciones/items; esos datos operativos existian antes y no fueron sembrados por F6. Dumps sin cifrado/copia off-host; no hay archivos operativos para ensayar BD+evidencias reales; no satisface recuperacion de host/RPO/RTO productivos.

### Verificaciones Y Aceptacion

- Backend F6:30 passed PG aislado. Incluye4/2/1, vacios, precision, meses/leap day, formulas CSV/metadata, alcances negativos, foto tras cambios de catalogos/tareas, inmutabilidad SQL, vacio/futuro/solape/plan contraido/version409, limites/auditoria fallida/transporte y carreras create/recalculate/finalize. Escritura concurrente confirmada entre dos lecturas del reporte no cambia snapshot. No SQLite ni fixtures persistidas en origen.
- Regresion backend global final:149 passed con PostgreSQL en288.51s; sin opt-in85 passed/64 skipped en17.32s. Expectativa historica0004 corregida a0005 en prueba vigente de roles; CREATE de runtime/migrador revocado comprobado. Ruff format/check y pip check correctos; unico warning conocido TestClient/httpx, sin actualizar dependencias. Precheck init-dev confirmo cluster/base ya activos, sin migraciones/seeds ni cambios de configuracion.
- Angular164/164 ChromeHeadless (10 F6), build AOT de produccion correcto en39.095s:392.86kB iniciales/98.85kB transferencia estimada, sin cambiar budgets/dependencias/lock. [Comprobador visual](../backend/tools/f6_visual.cjs): ChromeHeadless/CDP, perfil desechable y API interceptada;1280x900/360x900 CSS,68 solicitudes sinteticas, tablas5 filas, dos canvas no vacios por viewport (59291/21741 y21415/9965 pixeles), finales sin mutaciones, vacio bloqueado y409 conserva conclusion/bloquea reenvio. Sin overflow horizontal de documento; tablas con scroll interno; dialogo640px/331.19px. Capturas revisadas fuera del checkout en temporal ocote-f6-visual-h3d4xu. Un intento necesito sincronizacion CDP y otro agoto condicion DOM; repeticion instrumentada paso sin cambiar la aplicacion. No E2E autenticado, capacidad ni accesibilidad AA homologados. Visor integrado no disponible; su timeout no es evidencia funcional.
- Smoke real tras reiniciar API F6 en127.0.0.1:8000:live200,ready200/403 sin token, maintenance ausente, CREATE temporal=false. Angular existente conserva8443; PG18.4 permanece activo sin reinicio. Sin archivos/manual edits bajo database/, cambios a scripts/helpers historicos/package-lock ni commits/ramas.
- Documentacion sincronizada en README, runbook, SDD, arquitectura, entorno/entrega y guias de agentes: nueve archivos,279 enlaces/anclas locales, nueve JSON y fences/IDs RF/RN/D/F correctos. git diff --check correcto e indice sin cambios; rutas protegidas sin diff. Validacion estructural no demuestra comportamiento, render, aceptacion ni homologacion operativa/productiva.

Aceptacion del operador pendiente en https://localhost:8443: A/G revisan filtros/denominadores, crean un periodo deliberado, recalculan/comparan cortes, finalizan solo periodo concluido con conclusion y contrastan JSON/CSV con la foto; L solo departamento/finales; C no recibe modulos ni datos. No inventar calendario/evaluador ni generar pruebas en origen para aparentar aceptacion. Cierre operativo F5 y configuracion/ClamAV reales siguen pospuestos; F7 requiere autorizacion nueva y sus puertas. No renovar excepciones automaticamente ni anunciar seguridad productiva por pasar tests/build.

## 18. Evolucion empresarial documental

Solicitud del titular2026-11-25: ampliar exclusivamente normativa/arquitectura/datos/formularios/entrega. No implementacion ni autorizacion F7+. Punto de partida instalado confirmado documentalmente por acta17: head20261125_0005,20 tablas contando Alembic y seis releases terminales; no nueva consulta de BD en esta tarea. Evidencias149 backend/164 Angular/build pertenecen al cierre F6, no a estas capacidades futuras. No iniciar/consultar/reiniciar servicios, migrar, configurar antivirus ni probar proveedores por esta ampliacion.

### Alcance y trazabilidad nueva

- [SDD empresarial](01-spec-driven-development.md#8-evolucion-empresarial-propuesta):20 RF nuevos RF-16..35,13 RN nuevas RN-08..20,8 decisiones propuestas D09..16, matriz ampliada y contratos de formularios/UI/API. Dominio canonico y cuatro roles sin cambios; no rankings ni reemplazo del calendario manual RN-06.
- [Arquitectura empresarial](02-arquitectura.md#8-arquitectura-empresarial-proyectada):47 tablas nuevas proyectadas, claves/indices/triggers/grants, boveda, actores tecnicos, outbox/leases y transicion aditiva. No tablas creadas ni compromiso de un numero final de esquema antes de revisar cada release.
- [Entrega futura](05-paquetizacion-instalacion-y-actualizaciones.md#9-entrega-empresarial-sin-archivos-operativos) y [portabilidad](04-entorno-y-portabilidad.md#9-portabilidad-empresarial-proyectada): wizard seguro, PG local/externo, bootstrap sellado, configuracion BD, rotacion/restore y actualizacion incremental con protocolo seccion7 de guia05.
- README/runbook/AGENTS/adaptador distinguen instalado/proyectado. Las cinco revisiones0001..0005 y herramientas backend/tools/f1_local.py..f6_local.py/f6_visual.cjs son intocables; tampoco codigo backend/src, scripts, lock ni database. La propuesta no elimina .env existentes ni cambia AUTH_ORIGIN o credenciales.

### Orden recomendado y puertas

Dependencias ejecutables propuestas exclusivamente lineales: F7 depende de F6 y cierre de gates operativos indicados; F8 de F7; F9 de F8; F10 de F9; F11 de F10; F12 de F11. Referencias de diseno a tablas/contratos posteriores no crean prerrequisitos circulares ni autorizan adelantarlos. Cada fase requiere orden de trabajo expresa con alcance/entorno/destinos de pruebas y custodia, revision SDD y evidencia propia; ningun estado actual se cambia a iniciado por esta tabla.

| Fase | Entrega propuesta y RF principales                                                                                                                | Puerta de entrada                                                                                                                                                                                                                  | Definition of Done discriminante                                                                                                                                                                                                                                                                                                                                                                                                      |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| F7   | Endurecimiento/instalador/wizard, PG local o externo, bootstrap/boveda/configuracion minima, backup/upgrade in-house. RF-16..18, base RF-19/20/35 | Autorizacion nueva; aceptar operacion F4-F6/cierre F5 con storage/ClamAV reales; resolver D07 soporte y61 alertas con cambio autorizado/pruebas, suplente independiente D06 y custodia/alcance productivo; aprobar D09/D10/D14/D16 | Instalar limpio y actualizar copia desde0005, segundo upgrade no-op; no datos demo. Wizard prueba roles/TLS/CA/btree_gist y se cierra; runtime no DDL ni credencial migrador. Restaurar BD+archivos+claves en host/destino aislado, contingencias mantienen maintenance. Paquete firmado/SBOM/SO homologado, UI minima para tecnicos existentes sin .env; entrega local y gestionada cada una con evidencia, no soporte nube supuesto |
| F8   | Centro de configuracion/flags/seguridad/branding, boveda UI, storage S3/Azure/MinIO/R2 y modos scanner. RF-17..20                                 | F7 aceptada; D09..D11/D13; proveedores/egress/retencion y audiencia aprobados                                                                                                                                                      | Configurar/probar/activar sin reinicio manual; revision consistente multiproceso y409. GET/logs nunca exponen secreto; prueba de tag invalido/rotacion/restore. Desactivar modulo/proveedor no elude cierre ni rompe evidencia; anti fail-closed real, branding1280/360/teclado/contraste. Compatibilidad certificada solo para adaptadores ensayados                                                                                 |
| F9   | Calendario laboral, dependencias/impedimentos, plantillas/recurrencia, campos/tags, comentarios/busqueda/vistas. RF-27..31/33                     | F8 aceptada; D13/D15; reglas de bloqueo, delegacion worker y clasificacion de comentarios aprobadas                                                                                                                                | DAG concurrente sin ciclos; intervalos de bloqueo sin doble conteo; generar ocurrencia exactamente una vez en dominio aun con reintento. service_principals/actor tecnico y outbox basicos disponibles sin API externa; no atribucion humana ficticia. Campos requeridos y permisos no invalidan fotos; festivos/flags no cambian RN-02/RN-03/RN-06. Busqueda/snippets/facetas y menciones sin fuga por rol                           |
| F10  | Bandeja/reglas, SMTP/HTTP, Teams/Slack/Telegram/Discord/Google Chat y feeds iCal. RF-21/22/26 parcial/32                                          | F9 aceptada; D11/D15, egress/proveedores/audiencias/consentimiento y cuotas aprobados                                                                                                                                              | Outbox+dominio atomicos, lease/fencing/dedup y reintentos probados; revocar alcance antes de envio bloquea datos. Quiet hours/DST y calendario laboral correctos sin duplicar alerta. Pruebas rotuladas aisladas; feed revocable/expirable y C solo asignadas. Aceptacion proveedor no se presenta como lectura humana                                                                                                                |
| F11  | API scopes/webhooks, DevOps, SSO OIDC/SAML/LDAP-AD y sync calendario CalDAV/Outlook/Google. RF-23..26                                             | F10 aceptada; D11/D12/D15, IdP/protocolos/mapeos/JIT/egress y endpoints externos autorizados                                                                                                                                       | Hash key/one-time/revocacion/CIDR, scopes positivos/negativos por comando. HMAC/replay/SSRF/rebinding/dedup, dead-letter/replay y limites. SSO sin auto-admin/email takeover, ultimo admin local/emergencia y revocacion probados; misma seguridad de sesion. Commits/calendarios no cambian fechas/avance; cada proveedor homologado por separado                                                                                    |
| F12  | CSV/XLSX dry-run/commit, XLSX/PDF ejecutivos y consola ampliada salud/backup/retencion/update. RF-34/35                                           | F11 aceptada; D14, librerias de parseo/render y agente/plataformas/retencion aprobados                                                                                                                                             | Dry-run sin dominio y commit atomico/idempotente incluso tras concurrencia/corte; ZIP bombs/macros/formulas rechazadas. Export final reproduce foto y limites/alcance/auditoria F6. Agente sin shell ni restore origen, backups cifrados con restore aislado, fallos dejan maintenance; no purga historica ni SLA inferido                                                                                                            |

La aceptacion real de almacenamiento/ClamAV pendiente F5 es puerta operativa, no desarrollo anticipado de S3/centro F8: en F7 solo se configura por UI el adaptador privado/ClamAV existente y se migra su configuracion tecnica al registro BD. Conectores externos nuevos permanecen ausentes/deshabilitados hasta su fase. Si esas puertas no pueden cumplirse, F7 sigue bloqueada; no se presume otra excepcion ni se extiende2026-12-24.

### DoD comun empresarial

Antes de cada implementacion: aprobar requisitos/rangos/DTO/OpenAPI, threat model y clasificacion/retencion; elegir librerias mantenidas y actualizar lock solo con permiso. Revisiones nuevas expand/backfill/validate/contract desde head admitida, pruebas PostgreSQL reales aisladas, no tocar0001..0005 ni helpers de evidencia historica. No cambiar formulas para una demo ni seeds de usuario/calendario/canales/plantillas/catalogos por conveniencia.

Cada entrega adjunta pruebas por cuatro roles y scopes de servicio cuando apliquen, rutas directas y colecciones/agregados/errores; concurrencia409 conserva valores; audit/task_history append-only y fotos/fechas originales preservadas. UI verifica1280/360px CSS, zoom200%, teclado/foco/lector, estados sin configurar/vacio/error/prueba/conflicto, secretos write-only, tablas5/10/20/50 y tokens OCOTE. Validacion SQL incluye triggers/grants/RLS solo si expresamente implementada, no SQLite como PG. Requiere build/regresion focal/global segun riesgo, revision seguridad y aceptacion operativa registrada; no homologacion por screenshots o mocks.

Una fase no cambia exposicion local a red compartida/productiva por implicacion. Los presupuestos de conexiones/colas/volumen/latencia/RPO/RTO se acuerdan y miden en entorno autorizado; no prometer capacidad empresarial por el inventario de funciones. Diferenciacion propuesta: trazabilidad de compromiso original, gobernanza departamental sin ranking, operacion soberana y configuracion segura por UI; no estudio comparativo de mercado ni paridad verificada.

### Evidencia de esta ampliacion documental

Comprobacion estructural: nueve Markdown actualizados,312 enlaces locales/anclas resueltos, nueve JSON validos y fences balanceados; definiciones nuevas RF-16..35/RN-08..20/D09..16 unicas/consecutivas y47 tablas proyectadas sin duplicados. IDs RF-01..15/RN-01..07/D01..08/F0..F7 preservados; filas RF/D heredadas y seccion canonica RN-01..07 comparadas contra Git sin cambios. git diff --check correcto. Huella SHA-256 conjunta de94 archivos tecnicos protegidos (excluye backend/README.md documental permitido):4514b86fd468541f87b334727c9cd6ffb7f98c35d5472900d459cecb68e6c777, identica antes/despues. Sin backend, frontend, init-dev, SQL ni integraciones ejecutados. Estas comprobaciones no prueban diagramas renderizados, implementacion/seguridad runtime, proveedor, migracion o aceptacion de cliente; resultados F6 anteriores no se presentan como reejecutados.

## 19. F7 autorizada: ejecucion en curso

**Ajuste de alcance vigente del titular (2026-11-25):** esta sesion cerrara exclusivamente revision0006, boveda AES-256-GCM, configuracion BD de almacenamiento privado local/ClamAV fail-closed, protocolo de respaldo/restore aislado/preservacion, pruebas PostgreSQL reales, reinicio/smoke de API y documentacion. Setup Wizard, instalador y empaquetador/firma/SBOM in-house pasan al cierre final del proyecto despues de branding y F8..F12; no son gate de cierre de este incremento reducido ni funciones implementadas. No se autoriza iniciar F8..F12 por este cambio. Las exigencias de custodia/aceptacion y homologacion del cliente siguen siendo puertas de la entrega final. No modificar revisiones0001..0005, helpers F1-F6, scripts, lock Python ni datos previos.

Entrada privada: tarea visible VS Code **OCOTE F7: credencial administrativa**, con foco/terminal dedicada, ejecuta tools.f7_local authorize. El relevo administrativo entre esa tarea y las herramientas locales usa DPAPI del usuario Windows, ACL privada, fuera del checkout, caducidad60min, sin overwrite ni secreto en argumentos/logs/chat. No es MASTER_ENCRYPTION_KEY, no se distribuye al runtime/cliente ni conecta/migra por capturarlo. Revocar al terminar; una autorizacion ausente/expirada bloquea ensayos y nunca habilita fallback administrativo. La herramienta F7 todavia no implementa apply: registrar autorizacion no equivale a0006 ni a protocolo de release aprobado.

El titular autoriza expresamente F7 el2026-11-25: endurecimiento D07, revision nueva0006, boveda AES-256-GCM, bootstrap sellado, wizard aislado, configuracion BD/UI de almacenamiento privado local y ClamAV existentes, salud y paquete in-house. F8..F12 permanecen bloqueadas. Esta autorizacion sustituye los bloqueos de inicio anteriores, no sus evidencias historicas ni las puertas de liberacion al cliente. No se declara implementacion, migracion o cierre hasta registrar pruebas reales.

D07: se autoriza modificar package.json/package-lock.json y configuracion/codigo Angular estrictamente necesarios para una linea con soporte oficial y sus bibliotecas compatibles; no npm audit fix --force. backend/requirements.lock permanece inmutable; cryptography50.0.2/AES-256-GCM ya verificado con datos sinteticos en memoria. Preflight npm:61 alertas (2 criticas/19 altas/33 moderadas/7 bajas); no son excepciones renovadas ni resultado posterior de remediacion.

D06: LUIS ANGEL VALLEJO - DESARROLLADOR trabaja como autor unico de software en desarrollo local/generacion de artefactos, sin socio ni segundo operador interno inventado. Esa modalidad no bloquea desarrollo/ensayos locales autorizados; no representa custodia operativa de un cliente. Cada instancia cliente debera registrar en BD operador titular y suplente independiente, con nombres/contactos distintos, y acreditar su capacitacion/recuperacion antes de marcar entrega operativa completa. Consola y checklist distinguiran ingenieria del producto, custodia incompleta y homologacion del servidor final. No se precargan custodios ni se fabrican aceptaciones.

Estado inicial: checkout limpio, F6 segun acta17/head20261125_0005; no consulta de BD por el preflight D07. Revisiones0001..0005, tools/f1_local.py..f6_local.py/f6_visual.cjs, scripts y datos previos protegidos. Pruebas y estado de ejecucion pendientes de registrar en esta seccion.

### Avance tecnico verificado, no cierre F7

Alcance ratificado en la continuacion: incluye explicitamente custodia/salud BD/API/Angular junto con boveda y proveedores locales; se mantienen wizard y empaquetado para cierre posterior a F8..F12, sin autorizar estas fases. Antes de aplicar al origen:0006 aditiva ensayada dos veces/no-op/grants sin seeds;28 pruebas F7 (27 aprobadas antes de ampliar reescaneo, las dos afectadas por esa ampliacion aprobadas); backup/restore UUID con secreto sintetico cifrado y copia DPAPI descifrada; Angular170/170 globales y7 focales posteriores con render real, build413.89kB y visual Playwright1280/360 CSS aprobados. PG0:105/72 omitidas antes de ampliar una prueba PG. PG1 global previo:175 aprobadas y dos fallos identificados: test historico F6 corregido/fijado a0005 y aprobado; ready del origen aun0005 debe fallar hasta release. Se repetiran suites finales tras aplicar. Ruff/pip limpios; origen consultado sin mutar:0005,20 tablas,seis releases, API activa y tres conexiones runtime idle. Parada/release/reinicio pendientes, no se declara cierre por estos prechecks.

- Actualizacion oficial18->19->20->21 sin force/commits; versiones resueltas Angular21.2.26, CLI/build21.2.31, Material/CDK21.2.14, ngx-echarts21.0.0, TypeScript5.9.3 y zone.js0.15.1, Node22.21.1/npm10.9.4 sin cambiar. Migraciones intermedias20 completadas explicitamente tras interrupcion de instalacion; todas las obligatorias21 terminadas. Ajustes locales: await de Web Locks sin fallback, tokens Sass publicos de botones por variante/radios8px. Presupuestos originales intactos.
- npm run build aprobado: inicial412.89kB/transferencia estimada102.56kB;164/164 ChromeHeadless158 aprobadas. npm ls --all sin problemas. npm audit:0 criticas/0 altas/21 moderadas/0 bajas; soporte anterior18 sustituido por linea21 LTS, no soporte perpetuo ni riesgo residual aceptado por inferencia. Las21 moderadas siguen pendientes de evaluacion antes de liberar al cliente.
- Nuevo nucleo app/core/vault.py y tests/test_f7.py: envoltura AES-256-GCM por instancia/proposito/version, nonces CSPRNG, autenticacion owner/UUID, rotacion conservando material anterior, repr sin ciphertext, DPAPI Windows con entropia de instancia/ACL y escritura O_EXCL sin overwrite.15 pruebas focales aprobadas, incluidas manipulacion/instancia incorrecta/sello inexistente/DPAPI real. No prueba aun la futura persistencia/rotacion transaccional BD, endpoints write-only ni backup/restore de boveda real.
- Suite backend OCOTE_RUN_PG_TESTS=0:100 passed/64 skipped/una advertencia conocida Starlette-httpx; Ruff y pip check limpios. No se modifica requirements.lock para eliminar el aviso. No se ejecuto OCOTE_RUN_PG_TESTS=1 sin credencial administrativa.
- init-dev.sh --check:PG18.4 ya activo/base exacta, sin arranque ni migraciones/seeds. No consulta de filas de negocio, generacion de raiz persistente ni alteracion de claves/origen/cookies/bootstrap. Las claves DPAPI de pruebas solo existieron en temporales sinteticos; no son la raiz de instancia ni material de recuperacion de cliente.

Bloqueo de ejecucion PG: PGPASSWORD administrativa no esta exportada en el terminal del agente. Se requiere entrada privada por el operador para crear/eliminar exclusivamente destinos UUID aprobados y verificar backup/restore antes de0006; no se solicita por chat ni se infiere credencial a partir del runtime. Faltan0006/modelos/persistencia/DTO/API/UI de custodia e integraciones, wizard/instalador separado, f7_local, empaquetador/firma/SBOM, suites PG, revision visual1280/360, migracion principal/smoke y arranque final. F7 no esta entregada; F8..F12 permanecen bloqueadas. Siguiente paso: habilitar credencial local temporal y continuar el primer ensayo aislado, no ejecutar helpers apply historicos ni migrar origen sin el protocolo nuevo.

### Cierre del incremento F7 acotado

Autorizacion efectiva del titular:0006, boveda AES-256-GCM, proveedores privados locales/ClamAV BD verificados/fail-closed, custodia operativa cliente titular/suplente, salud administrativa, /api/v1 y Angular, suites completas PG0/PG1/ChromeHeadless/build/Ruff/pip/visual1280 y360 CSS, release/reinicio API y nueve documentos. Setup Wizard e instalador/empaquetador/firma/SBOM in-house diferidos expresamente al cierre final despues de branding/F8..F12; esas fases siguen bloqueadas hasta autorizacion propia. No se cierra homologacion/entrega operativa cliente ni proyecto completo.

**Implementacion:** [0006](../backend/alembic/versions/20261125_0006_vault.py) aditiva/sin seeds con seis tablas: deployment_instances, configuration_revisions, secret_key_versions, encrypted_secrets, integration_configs e integration_health_checks. Boveda AES-256-GCM con DEK por proposito/epoch, AAD por instancia-owner-proposito-version, nonces CSPRNG/unicos, tags de biblioteca incluidos en ciphertext, historial append-only y rotacion DEK transaccional acotada100/413. GET solo metadatos y ningun decrypt web. Raiz256 DPAPI del usuario/UUID fuera del checkout, no regenerable al arrancar; JWT/CSRF/health/credenciales SQL anteriores preservados, no migrados/rotados por registrar secretos en boveda.

Custodia cliente con nombres/contactos nullable/distintos normalizados, expected*version/motivo/auditoria, sin datos ficticios ni homologacion por llenar contactos. Proveedores JSON tipados local_storage/clamav solo loopback; guardar invalida prueba/activacion, test versionado con sonda UUID propia y comprobacion limpio/EICAR/frescura, activacion separada exige prueba<=15min de config_revision. Fallo queda inactivo y persistido. Evidencias consume solo BD activa/verificada, sin fallback EVIDENCE*\*, revalida ACL/firma/escanea cada carga y conserva503 ante fallo; cambiar raiz con objetos requiere migracion aprobada. API /api/v1/admin y consola standalone /administracion/infraestructura solo admin;403 por API directa G/L/C y409 sin reenvio hasta descarte/recarga.

**Release aplicada:** intento7db5ca6c-be1c-4f38-a10d-11007bd8ca2c, request_id d979d8ac-0231-448f-ac8a-f332058aa3d1,2026-11-25T22:41:48Z..22:41:59Z. Fuente20261125_0005, destino20261125_0006. [Herramientas nuevas](../backend/tools/f7_local.py)/[protocolo F7](../backend/tools/f7_release.py), sin tocar revisiones/helpers/scripts/lock Python protegidos. Se detuvo solo API8000 verificada, sin escritores; lock persistente/mantenimiento, backup antes de DDL y restore UUID con upgrade/no-op bloqueantes, upgrade origen/no-op y grants negativos. Tres dumps/restores: before (ademas upgrade aislado), recorded y terminal (ambos raiz DPAPI verificada). Comparacion estructurada de filas/columnas/constraints/indices/funciones/triggers: filas F6 intactas, releases terminales previas conservadas, catalogo/BD legacy intactos. Se genero solo identidad tecnica331b3cce-401c-468e-b1c8-3b0ede344fc8/raiz nueva de boveda, no personas/configuraciones/fixtures.26 tablas contando Alembic, siete releases, nuevo intento succeeded/F7_LOCAL_VERIFIED; mantenimiento retirado.

Artefactos privados fuera del checkout: LOCALAPPDATA/OCOTE/f7-releases/f7-7db5ca6c-be1c-4f38-a10d-11007bd8ca2c contiene eventos, manifiesto, before/recorded/terminal.dumps y manifests, copia master.dpapi. No publicar. Raiz activa LOCALAPPDATA/OCOTE/vault/331b3cce-401c-468e-b1c8-3b0ede344fc8/master.dpapi. Restore adicional de UUID sintetico con ciphertext real y copia DPAPI fue descifrado; valida misma cuenta/equipo Windows, no recuperacion interequipos/off-host ni custodia cliente. El manifiesto de fuentes/evidencia no es paquete firmado/SBOM.

**Verificacion final:**

Limite del editor: get_errors conserva diagnosticos de Angular Language Service sobre standalone/imports Material tambien en componentes existentes, aunque CLI21/build de produccion y171 ChromeHeadless (incluido render real del template nuevo) pasan. No se declaran limpios esos diagnosticos ni se modifica codigo valido para silenciarlos; refrescar el servicio de lenguaje/editor y el frontend8443 conserva pendiente operativa de entorno, distinta de un fallo de los gates ejecutados.

- Backend OCOTE_RUN_PG_TESTS=0:105 passed/73 skipped; OCOTE_RUN_PG_TESTS=1:178 passed, una advertencia conocida Starlette/httpx en ambas, sin cambiar requirements.lock.28 pruebas F7 incluidas. Fallos intermedios de fixtures departamentales/expectativas historicas0005 se corrigieron conservando sus invariantes; test F6 fijado a destino0005, readiness/roles actuales exigen0006. Ruff check backend y pip check limpios.
- Angular21:171/171 ChromeHeadless158, incluye render real de nueva consola; npm run build413.89kB inicial/103.60kB transferencia estimada, sin aumentar presupuestos. Audit registrado0 criticas/altas y21 moderadas pendientes; no audit limpia ni aceptacion de riesgo cliente.
- Playwright aislado: las cuatro pestañas a1280 y360 CSS medidos, sin desbordamiento de pagina, logo/fuentes cargados; formularios storage/ClamAV/custodia/boveda y409 retienen valor secreto sintetico exacto, Guardar bloqueado y descarte/recarga explicitos. Dialogo640 CSS escritorio/345.59 CSS movil, sin solapamiento. API100% interceptada/ninguna escritura origen. Servidor de revision8444 porque8443 servia build anterior; AUTH_ORIGIN8443/cookies/Web Locks intactos.8444 no es origen de autenticacion real. Capturas en recursos de la sesion, no Git ni datos reales.
- API reiniciada127.0.0.1:8000, live200/alive y ready200/ready con monitor sin imprimir token. Relevo administrativo DPAPI eliminado al concluir PG; archivo ausente, PGPASSWORD no presente en terminal/runtime. PG18.4 sigue activo. Lectura final:0006/26 tablas/siete releases/una identidad tecnica/cero proveedores; datos anteriores preservados, custodia incompleta/cargas cerradas.

Siguiente paso permitido sin inventar datos: operador cliente debe registrar titular/suplente reales, seleccionar directorio privado existente con ACL/subdirectorios correctos, disponer ClamAV real fresco y completar pruebas/activacion/aceptacion/recuperacion conforme D05/D06. El frontend existente8443 requiere recarga/reinicio con este codigo para usar la nueva consola; no bajar Secure ni cambiar AUTH_ORIGIN para usar8444. Branding/F8..F12 requieren autorizacion separada; wizard y empaquetado quedan para el cierre final posterior. No repetir apply F7 ni editar0006; proximo esquema solo0007 o posterior.

## 20. F8 autorizada

El titular autoriza expresamente F8 e integracion de las tres variantes oficiales de public/logos el2026-11-25. Incluye centro de configuracion BD, politicas dinamicas de seguridad/sesion/limites RN-09, flags solo de codigo instalado, branding institucional privado/escaneado/recodificado y contraste WCAG AA, conectores S3-compatible/Azure con egress/firma/credenciales write-only y pruebas aisladas RN-10. Se adelantan exclusivamente calendar_configs/calendar_holidays y calculo de dias habiles RN-13 desde F9; no feeds, sincronizacion, recurrencia, alertas enviadas ni ninguna otra capacidad F9..F12. No cambia RN-01..07 ni America/Mexico_City.

### Estado F8 tras la release0007

**F8 cerrada local/sintetico:** PG1 completo sobre el ajuste final del flush: **223 aprobadas/0 fallidas/una advertencia conocida,596.53s**. Ejecucion2026-11-26T02:54:31.377968Z a03:04:38.218649Z; este ultimo instante registra resultado y ausencia del relevo ya revocado. Comando tools.f8_local pg-tests --test-slice all, salida pytest sin omitidas; Starlette/httpx mantiene su advertencia, sin instalar dependencias nuevas. Relevo usado solo por el runner, revocado/eliminado inmediatamente en finally antes de comparar huellas o editar documentos; ausencia confirmada. Evidencia privada definitiva LOCALAPPDATA/OCOTE/f8-final-gates/ca9c9b4c-17cf-4e3d-a5f4-4258abc032d7: before.json, after.json, pg1-result.json, salida redactada pg1.stdout.txt/pg1.stderr.txt y verification.json. Las32 tablas/configuracion/instancia/raiz y codigo/locks/scripts/migraciones coinciden antes/despues; originales, registros operativos, auditoria, ledger y politica/flag capturados preservados. Head0007/8 releases terminales intactos; cero bases UUID restantes, live200/ready200/https://localhost:8443 en200. No se repitio apply0007 ni se hizo DDL/seeds sobre origen. Se cierra el incremento F8 autorizado, no homologacion cliente/proveedor/ClamAV real ni permiso F9..F12; cargas cerradas y custodia pendiente. Los intentos fallidos y las recuperaciones puntuales siguientes son antecedentes conservados, no puertas pendientes del cierre.

Actualizacion operativa posterior autorizada por el titular: servidor Angular antiguo8443 detenido; preview52650 cerrado. Angular21/F8 actual sirve https://localhost:8443 en127.0.0.1 con SSL/proxy originales, chunk enterprise-page y hashes de los tres logos verificados por HTTPS. API8000 reiniciada sin PGPASSWORD; AUTH_ORIGIN/Secure intactos. PG se encontro detenido con PID21828 huerfano tras interrupcion de consola/parada19:35; helper rechazo arranque, y el titular aprobo aparte copia ACL privada/hash y retirada exclusiva de ese PID tras doble comprobacion de proceso/puerto. init-dev/check posteriores aprobados, sin reset/migraciones/seeds; evidencia y limites en [entorno](04-entorno-y-portabilidad.md).

Diagnostico de /tasks y /timeline: SELECT con runtime confirma head0007/grants correctos, incluido last_seen_at. En la revision inicial habia0 security_policies/0 feature_flags y el guard bloqueaba por configuracion pendiente. Tras captura explicita del titular, nueva consulta confirma1 politica y flag timeline=true; otros modulos no se habilitaron por inferencia. /tasks y /timeline?kind=task sin sesion retornan401; no se fabricaron tokens, politicas ni identidades para forzar200. Prueba autenticada real posterior desde la UI compartida https://localhost:8443: GET /api/v1/tasks?limit=5 retorna200/request_id a5950afc-8091-4974-9823-767708b34b4f y GET /api/v1/timeline?kind=task&limit=5 retorna200/request_id afcd0fbe-28d3-4c1c-9683-66ae8427ce55, sin alertas, Timeline renderizada y abierta al finalizar. Sin mocks ni extraccion de contrasenas/tokens; sin nuevo GRANT ni cambio de consulta/esquema. La referencia historica a7b0687b-1f0b-4268-bae5-a3e3bd87a64b no pudo correlacionarse a un log persistido y no se le atribuye excepcion SQL concreta. Esta incidencia queda verificada; PG1 final223 aprobadas es evidencia independiente de estos dos GET.

**Intento previo222/1 conservado:** ejecucion completa sobre las correcciones anteriores: **222 aprobadas/1 fallida/una advertencia,320.13s**. Inicio2026-11-26T02:31:14.013626Z/final y relevo ausente02:36:39.875211Z. No fallaban los rechazos500 ni el historial; test_real_logout_password_origin_and_csrf recibia503 en lugar de204 tras rechazo/cambio de contrasena. El reset y el cambio hacian dos touch(user) antes de flush, violando NEW.version=OLD.version+1. Se agrego db.flush() tras reset exitoso en reauthenticate antes de otra mutacion, misma transaccion/sin commits ni DDL. Regresion local ampliada de bloqueo/reset/versiones consecutivas, PG0 posterior147/76 omitidas/7.97s y Ruff/pip aprobados. La PG1 final223 aprobadas valida ese ajuste y sustituye el estado pendiente de este intento, no sus hechos historicos.

Relevo del intento222/1 revocado inmediatamente en finally antes de diagnostico/correcciones, ausencia confirmada; administrador nunca exportado al runtime. Evidencia privada historica LOCALAPPDATA/OCOTE/f8-final-gates/ec69f9c1-5536-4a50-9c73-fce80abef28c: before.json, after.json, pg1-result.json, salida redactada y verification.json.32 tablas/instancia/raiz/head0007/8 releases/codigo intactos en ese intento; cero UUID y live/ready/8443 en200. Despues se ajusto el flush y se requirio otra captura privada para probarlo; la nueva PG1 final223 aprobadas ya cubre esa version. Nunca secretos por chat, renovacion silenciosa ni repeticion de apply0007.

Incidencia posterior al intento222/1: live200/frontend8443 en200 pero ready503; check y listeners confirmaron PostgreSQL detenido, con postmaster.pid23516 residual. El titular aprobo nuevamente, de forma puntual, retirar solo ese PID tras doble verificacion nativa de proceso/listener/pg_ctl y copia ACL privada/hash. Copia LOCALAPPDATA/OCOTE/runtime-diagnostics/9d226cff-81e5-43e2-82c3-42feff8b4b96/postmaster.pid.saved, SHA25667461986150ce45322fdbf5fe4d9a3fba479916af96b39b154d8848861c6866b. Helper init-dev y check posteriores aprobados, sin reset/seeds/migraciones ni otros archivos de datos alterados manualmente. Nuevo baseline confirmo las32 tablas/instancia/raiz iguales al estado anterior a la incidencia. El siguiente intento a674275a-026a-44b6-9ad5-688c7a2ded13 se detuvo con VAULT_UNAVAILABLE antes de pytest, evidencia bajo LOCALAPPDATA/OCOTE/f8-final-gates; no cuenta como suite PG1. Relevo revocado/ausente,32 tablas/codigo/raiz intactos, cero UUID y live/ready/8443 en200. Se abrio de nuevo la tarea visible y el titular sello una captura efectiva para la PG1 final223 aprobadas. Nunca renovar/reutilizar sellos ni retirar otro PID sin nueva autorizacion.

**Intento anterior conservado:** PG1 de219 aprobadas/3 fallidas/una advertencia,278.50s. Dos fallos500 por tipos de evento ajenos al CHECK inmutable de audit_events se corrigieron mediante security_denied con after.code REAUTHENTICATION_REQUIRED/REAUTHENTICATION_LOCKED. El tercer fallo esperaba10 eventos con default5: el test solicita limit=10. Se agrego regresion local de diez rechazos/bloqueo. Esas correcciones se incluyeron en la PG1 posterior de222/1; esta evidencia no se elimina ni se presenta como un gate aprobado.

En el intento219/3, wrapper con revocacion en finally antes de diagnostico/correcciones/documentacion y ausencia confirmada. Evidencia privada LOCALAPPDATA/OCOTE/f8-final-gates/0b027124-b5cc-471a-a84b-66ddcb8090fa: before.json, pg1-result.json, salida redactada y after-failed-pg1.json. Lecturas REPEATABLE READ/READ ONLY runtime verificaron las32 tablas/configuracion/instancia/raiz/head0007/8 releases intactos, cero UUID y live/ready/8443 en200. Despues cambiaron servicio y dos tests para reparar fallos; se exigieron nuevas capturas privadas para las siguientes suites y revocacion al terminar. Esa secuencia concluye con PG1 final223 aprobadas y cierre en nueve documentos; no autoriza nueva migracion/apply0007.

**Origen verificado por SELECT runtime:** PG18.4/127.0.0.1:5432/ocoteAppDatabase exacta/head20261125_0007,32 tablas contando Alembic,8 releases terminales (7 succeeded y1 failed historica preservada), sin mantenimiento. Instancia331b3cce-401c-468e-b1c8-3b0ede344fc8 y root_key_ref/copia DPAPI anteriores preservados; no otra raiz ni seeds F8.0001..0007 quedan inmutables; siguiente esquema requiere0008 y autorizacion. API127.0.0.1:8000 reiniciada sin PGPASSWORD; salud live/ready200 verificada, sin homologacion operativa ni exposicion nueva.

**Release y contingencia:** intento9ed8372f-72db-44e4-8829-0410973a8dce, requesta3b81ffc-da7d-4331-9e67-c6171be92491, evidencia privada LOCALAPPDATA/OCOTE/f8-releases/f8-<attempt>. API/escritores drenados, lock/mantenimiento, backup/restauracion UUID previa0006->0007/no-op/vault bloqueantes antes de DDL origen. Tras aplicar0007, la comparacion textual del indice uq_f8_local_kind fallo por casts equivalentes que pg_restore normaliza; mantenimiento/bitacora permanecieron, no se borraron hechos ni se repitio DDL. Resume comprobo intento/head/ledger running/root/preservacion, equivalencia estructurada pg_index y tabla de verdad exhaustiva de los tres kinds permitidos; restores resumed/terminal y secretos restaurados aprobados. Ledger propio succeeded a2026-11-26T00:40:41Z; mantenimiento retirado solo tras verificar. La incidencia inicial se conserva, no se presenta como primer intento limpio. Manifiesto local no es paquete firmado/SBOM/copia off-host ni prueba entre equipos.

**Backend/UI entregados en codigo:** seis tablas sin seeds, secuencia global de configuracion, politica dinamica/passwords/bloqueo persistente/login y reautenticacion, sesiones absolutas/inactivas, flags instalados/limites, branding privado y calendario civil. Centro Angular /administracion/configuracion con Seguridad/Modulos/Branding/Calendarios/Almacenamiento externo, reason/version/409 y permisos servidor. Formularios S3 SigV4/Azure Shared Key write-only/prueba/activacion <=10min; egress/TLS/DNS/IP/destino privado y sonda UUID propia, evidencia captura proveedor/revision/historico local. No identidad administrada Azure, servicio externo real homologado, retencion finita ni purga. Configuraciones reales/custodia/ClamAV pendientes; cargas cerradas.

**Seguridad posterior al gate PG1 de220:** blocklist offline NCSC/SecLists MIT fijada al commit1a7bb9127eca9e6ff2fc0301c597fe6e16a0cb56/SHA256c2e5696882c603b76bb67a47ee970897e5a76fc4c3f5547abe3d0ca340c576e0,99840 lineas/97747 normalizadas, integridad ausente/alterada503; no transmision de contrasenas. Contador/ventana/bloqueo persistentes y auditados en reautenticacion sensible; overflow civil422, listados ordinarios default5 y opciones de pagina BD en UI. Codigo/asset posteriores a la release, sin modificar0007 ni atribuirlos al manifiesto anterior o anunciar paquete firmado. PG1 final223 aprobadas valida el estado final, incluido el flush del reset.

| Gate                                            | Resultado vigente                                                                                                                                                    |
| ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PG0 completo tras flush del reset               | 147 aprobadas/76 omitidas,7.97s, advertencia Starlette/httpx existente                                                                                               |
| PG1 completo antes de ajustes finales           | 220 aprobadas/una advertencia,615.17s; historica, anterior al endurecimiento                                                                                         |
| PG1 anterior sobre endurecimiento final         | 219 aprobadas/3 fallidas/una advertencia,278.50s; historica, relevo revocado inmediatamente                                                                          |
| PG1 repetida con auditoria/historial corregidos | 222 aprobadas/1 fallida/una advertencia,320.13s; historica, antes del flush; relevo revocado                                                                         |
| PG1 final sobre ajuste del flush                | 223 aprobadas/0 fallidas/0 omitidas/una advertencia,596.53s; relevo revocado inmediatamente/ausente;32 tablas/codigo/raiz intactos, cero UUID; live/ready/8443 en200 |
| F8 local tras correcciones                      | 41 aprobadas/3 PG omitidas incluidas en PG0; integridad/comprometidas/fechas/rechazos y bloqueo cubiertos                                                            |
| Ruff backend/pip check                          | Aprobados, sin nuevas dependencias salvo Pillow autorizado                                                                                                           |
| Angular ChromeHeadless                          | 175/175,4 regresiones F8; warnings404 de configuracion en harness sinteticos existentes                                                                              |
| Build produccion                                | Aprobado,421.60kB inicial/106.17kB transferencia estimada                                                                                                            |
| Visual aislado                                  | 14 vistas1280/360 CSS, favicon y tres variantes naturalWidth>0, sin overflow/errores runtime; AA bloquea/409 conserva                                                |

Visual [helper F8](../backend/tools/f8_visual.cjs), Chrome/perfil desechable y API100% interceptada, artefactos privados temporales ocote-f8-visual-9btsud. Preview https://localhost:52650 por8443 ocupado/preexistente/compilacion anterior: no autenticar realmente alli ni modificar AUTH_ORIGIN=https://localhost:8443/Secure para hacerlo. Login oficial completo1200x660, navegacion texto1000x327 >=1280 CSS/isotipo256 a360 y favicon. Tres JPG originales sin cambios, derivados reproducibles [f8_assets](../backend/tools/f8_assets.py). Contraste sRGB >=4.5 sin redondear en estados/tokens acotados; no certificacion completa WCAG AA cliente. [Blocklist reproducible](../backend/tools/f8_passwords.py) verifica offline o descarga explicita solo commit/hash fijados y licencia empaquetada.

Protegidos scripts/database/helpers F1..F7/f6_visual/package-lock; lock Python solo entrada/hashes Pillow13.0.0 aprobados, httpx conserva pin al declararse runtime. Nueve documentos rectores sincronizados con F8 cerrada local/sintetico. Angular21/audit0 criticas-altas y21 moderadas es baseline previa, no audit nuevo limpio. Autor unico de ingenieria no es suplente cliente; D06/D07/exposicion limitada y ninguna identidad/configuracion inventadas. Proveedores/custodia/ClamAV reales pendientes, cargas cerradas. Resto F9..F12 bloqueado; wizard/instalador/empaquetado in-house al cierre final despues de F12.

Verificacion documental integral de este intento: nueve documentos,367 enlaces (365 locales y2 paginas externas accesibles),99 referencias a anclas,44 bloques delimitados y9 bloques JSON unicos comprobados. IDs RF/RN/D/F conservados respecto de HEAD; git diff --check aprobado. Comprobacion estructural, no certificacion de diagramas renderizados ni ejecucion de contratos futuros. Evidencia documentation-validation.json en el directorio privado del intento.

### Avance parcial historico anterior a la release

Estado: en curso, no implementacion completa ni migracion0007 aplicada. Revisiones0001..0006, scripts, helpers F1..F7/f6_visual y locks de dependencias protegidos; cualquier cambio de lock requiere nueva autorizacion expresa. Solo nueva0007 y herramienta f8_local, release con backup/restore UUID bloqueantes y preservacion exacta del origen. Entrada administrativa solo mediante tarea visible/relevo DPAPI temporal, nunca chat; revocar al terminar. Sin seeds sinteticos ni defaults que sustituyan configuracion del operador. Proveedores reales/custodia/antivirus no se inventan; compatibilidad se limita a adaptadores efectivamente ensayados. Wizard y empaquetador siguen diferidos al cierre final posterior a F12.

Avance parcial, no cierre: derivados reproducibles de los tres JPG oficiales integrados inicialmente en login/shell/iconos; originales conservados. El titular aprobo expresamente agregar Pillow13.0.0 y solo su entrada/hashes al lock Python para recodificacion segura; package-lock.json sigue protegido. Existen borradores de0007, reglas/servicios/API F8 y adaptadores S3 SigV4/Azure Shared Key con TLS/egress acotado, pruebas y activacion separadas. No se han ensayado contra servicios externos reales; identidad administrada Azure no esta implementada. La referencia de almacenamiento para evidencia nueva y la lectura historica estan conectadas en codigo, aun sin verificacion PostgreSQL F8.

Gate parcial reproducido: PG0 **144 aprobadas/74 omitidas**, Ruff backend y pip check limpios; advertencia de deprecacion Starlette/httpx, sin actualizar dependencias. Subconjunto F8:38 aprobadas/una PG omitida; incluye DPAPI Windows real con secreto sintetico/contexto exclusivo, expiracion y rechazo de overwrite, XML S3 privado/ambiguo/DTD, escaneo fail-closed, hash remoto y calendario civil/bisiesto. La integracion inicial de identidad tuvo111 pruebas Angular focales y build aprobados; no equivalen a suite/visual final F8.

Siguiente puerta: tarea visible `OCOTE F8: credencial administrativa` mediante `python -m tools.f8_local authorize`; entrada sin eco exclusivamente en terminal. El relevo dura60 minutos y no conecta BD al capturarlo. `python -m tools.f8_local pg-tests --test-slice f8` requiere ese sello y ejecuta la prueba opt-in0006->0007/no-op en destino UUID, sin aplicar al origen. Quedan PG1/negativos transaccionales y ampliacion de pruebas, formularios/configuracion frontend dinamica, endurecimiento restante, herramienta/protocolo de release, revision visual1280/360, sincronizacion de los nueve documentos y cierre controlado/API. No reiniciar el proceso API F7 con el codigo nuevo contra0006 ni declarar F8 entregada por estos gates parciales.

## 21. F9 autorizada, ejecucion en curso

**Estado final:** F9 cerrada local/sintetico el2026-11-26; ver cierre al final de esta acta. Se conserva este encabezado para enlaces historicos y se preservan los intentos fallidos siguientes.0008 aplicada/head0008/50 tablas/9 releases terminales; PG1 final294 aprobadas/0 fallidas. No repetir apply0008 ni interpretar pendientes historicos como permiso administrativo vigente.

Autorizacion expresa del titular2026-11-25 tras F8 cerrada: implementar RF-27..31/33 sobre PostgreSQL18.4/Angular21 LTS. F9 no cerrada ni migrada; origen conocido head0007/32 tablas/8 releases, sin seeds. Inventario F9 incluye service_principals, transactional_outbox, job_runs, dependencias/impedimentos, plantillas/versiones/recurrencias, campos tipados/opciones/valores, tags/asignaciones, comentarios/revisiones/menciones y saved_views; calendarios F8 existentes se reutilizan sin recrear tablas. Nueva0008 aditiva; actor tecnico expreso sin atribuir ejecucion automatica a humano. No notificaciones/transporte F10, API keys/SSO/webhooks F11 ni imports/reportes F12; wizard/empaquetador posterior a F12.

Reglas discriminantes: lock por plan antes de tareas UUID ordenadas y DAG concurrente; cierre finish-to-finish e impedimentos resueltos sin cambiar RN-03/originales/fotos RN-06. Recurrencia desactivada al crear, preview/fechas/responsables/politicas explicitas, calendario/revision/zona capturados, idempotencia por ocurrencia y permisos delegados revalidados. Campos7 tipos RN-16 y entidades plan/objective/task, comentarios task/objective y profundidad<=5, busqueda PostgreSQL/vistas con permisos antes de conteos/snippets. Flags instalados pero no precargados ni habilitados automaticamente.

Codigo implementado, pendiente de PostgreSQL real:18 modelos/revision0008 aditiva, CHECK/indices/triggers/grants y actor tecnico derivado. Servicios/routers `/api/v1` aplican flags, rol+departamento, expected_version/409 y auditoria: DAG/impedimentos, metadata de siete tipos/etiquetas/preflight, comentarios/revisiones/menciones, plantillas/preview/instanciacion, principales/recurrencias y busqueda FTS/vistas. Angular conecta Tareas/Kanban/Timeline/Administracion/Modulos, controles tipados, historial literal, preservacion409 y descarte explicito. No se ha anunciado disponibilidad en el proceso API de origen ni ejecutado PG1 F9. Readiness del artefacto nuevo exige0008; proceso existente conserva0007 capturado al arrancar, sin debilitar el gate.

Ensayo inicial interrumpido: evidencia privada LOCALAPPDATA/OCOTE/f9-rehearsals/c8ab0eb4-09ab-4510-8a77-273730a09d2c. Error al acceder al almacenamiento privado DPAPI mediante private_root, antes de pytest/conexion administrativa; no afirmar fallo ACL demostrado. Snapshots runtime antes/despues:32 tablas/raiz/instancia/configuracion identicas, head0007 y cero bases UUID. Ambos relevos F8/F9 revocados en finally y ausentes. No0008 aplicada ni nueva release/seed en origen. El preflight de almacenamiento ahora informa error acotado y authorize comprueba lectura privada del sello, sin imprimir secretos.

| Gate local sin administrador   | Resultado mas reciente                                                                                         | Limite                                                                                                                       |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| PG0 completo                   | 210 aprobadas/84 omitidas,11.77s, una advertencia conocida Starlette-httpx                                     | Previo al ensayo UUID2 aprobadas/13.01s y PG1 final294 aprobadas/528.27s; fixture de health ya verificada en PostgreSQL real |
| Ruff / pip check               | Aprobados, sin dependencias rotas                                                                              | Sin cambiar requirements.lock ni instalar dependencias                                                                       |
| Angular ChromeHeadless         | 186/186 aprobadas; focal F9:11                                                                                 | Advertencias404 de configuration en pruebas existentes; no equivale a API real                                               |
| Build produccion               | Aprobado,421.93kB iniciales                                                                                    | Sin ampliar budgets                                                                                                          |
| Visual propio aislado          | 38 capturas1280/360 CSS,216 solicitudes sinteticas,cero errores runtime                                        | API totalmente interceptada/perfil desechable; no E2E real ni homologacion AA completa                                       |
| Diagnosticos de editor focales | Sin errores en servicio/router y componentes/spec F9 revisados                                                 | Compilacion CLI y suites son evidencia ejecutable                                                                            |
| Documentacion/diff             | 9 documentos,374 enlaces locales/108 anclas/44 bloques/15 JSON-JSONC/14 IDs, sin fallos; diff --check aprobado | Validacion estructural; no acredita PostgreSQL ni semantica/render completo                                                  |
| Archivos protegidos            | Sin diferencias Git en revisiones0001..0007, scripts/database/logos/helpers historicos/locks                   | No se modificaron ni se incluyeron artefactos privados                                                                       |

**Bloqueo historico PowerShell resuelto por sustitucion autorizada, sin cambiar politica:** preflight anterior no pudo iniciar el programa (WinError1260); parser/consulta no ejecutados, sin conexion administrativa/detencion de origen. No atribuirlo al fallo DPAPI anterior. El titular autoriza ahora eliminar esa dependencia y drenar la API verificada: f9_local usa exclusivamente ctypes/Win32 para TCP IPv4/IPv6, handle estable, imagen/comando y directorio de trabajo del checkout, reconsulta del listener, TerminateProcess y espera de salida. Nueve pruebas cubren ausencia/listener ajeno/IPv6/wildcard/PID ambiguo/carrera/propietario incorrecto/listener restante; Ruff aprobado. Primer preflight nativo rechazo app.main:create_app --factory con rutas relativas y revoco ambos relevos antes de PG1. Control corregido para el factory real y directorio remoto: propiedad de API32604/127.0.0.1:8000 verificada sin detenerla. Nueva captura privada visible/explicita necesaria, no renovacion silenciosa. PG0 posterior207 aprobadas/84 omitidas/7.58s, misma advertencia conocida; pip/diff aprobados. Preview8445 cerrado; origen8000/8443 sin reinicio, PG1/release pendientes.

Visual mas reciente: LOCALAPPDATA/Temp/ocote-f9-visual-5BlR03/results.json y38 PNG fuera del checkout. Inspeccionadas nuevas capturas de formulario de campos/recurrencia360, plantilla1280 e historial360: texto literal, foco, scroll de formulario y acciones sin solapamiento. Verificaciones previas incluyen Kanban360/Timeline1280 y retencion409/422. Estas capturas sinteticas temporales no incluyen sesion del operador ni proveedores reales.

Herramientas propias preparadas: `tools.f9_local final-gates` comprueba TTL, ejecuta primero UUID0007->0008->no-op y protecciones, luego PG1 completo; solo despues drena exclusivamente la API loopback verificada y llama al release. `tools.f9_release` aplica lock/mantenimiento, backups privados/restores UUID conservando ACL, no-op, grants runtime/boveda y preservacion historica; fallo conserva mantenimiento/evidencia. `tools.f9_worker` es una pasada runtime explicita con presupuesto total1..100/idempotencia por cursor, revalida principal/owner/plantilla/responsable y pausa revocaciones; no daemon/scheduler SO instalado ni transporte externo. Las reglas usadas conservan calendario/revision/zona; cambios incompatibles tras uso se rechazan. No ejecutarlo contra origen0007 ni con PGPASSWORD. Pruebas puras/mocks de drivers no sustituyen ensayos PostgreSQL de herramientas/ACL/triggers/transacciones.

Incidencia del wrapper de evidencia tras nueva captura privada: aborto anterior a leer el relevo y a iniciar ensayo UUID/PG1, por RuntimeError del snapshot al no haber registrado todos los modelos SQLAlchemy. No fue un fallo de la credencial ni de PostgreSQL. Revocacion de ambos relevos ejecutada en finally; ningun drenaje/release/administracion iniciado. Correccion comprobada sin administrador importando el driver f9_release (registra el inventario completo) antes de snapshot:32 tablas/head0007/8 releases/cero UUID, propiedad nativa API reconfirmada sin detenerla y relevo F9 ausente. No modificar helpers inmutables ni renovar silenciosamente: nueva captura visible/explicita necesaria. Para el siguiente intento usar directamente el driver validado y registrar su salida redactada, sin otro wrapper de snapshots previo no probado.

### Ensayo UUID Real Fallido Antes De PG1

Con la nueva captura explicita del titular se ejecuto directamente f9_local final-gates, importando f9_release/modelos completos. Un primer comando de terminal se interrumpio sin arrancar el driver, sello aun presente; despues init-dev --check detecto PostgreSQL detenido. Arranque autorizado mediante init-dev y nuevo check aprobados, base existente conservada; ningun reset/initdb/seed/retirada manual de PID. PostgreSQL queda activo. El driver finalmente alcanzo el primer bloque real UUID0007->0008/protecciones, pero0008 fallo al compilar guard_f9_typed_value con SQLSTATE42601, syntax error at end of input en WHEN text. Resultado del bloque: fallo del ensayo de migracion y error de setup del ensayo de protecciones; no extrapolar un conteo definitivo de PG1 completo, que no llego a iniciarse. API no drenada/reiniciada por este bloque, release0008 no ejecutada y ningun mantenimiento creado/retirado.

Revocacion de ambos relevos en finally y limpieza UUID confirmadas por SELECT runtime: head20261125_0007/32 tablas/8 releases/cero bases UUID, sin mantenimiento; no repetir apply0007 ni anunciar50 tablas instaladas. Evidencia privada LOCALAPPDATA/OCOTE/f9-final-gates/75ff1b9c-9a31-4c72-9182-69b2accd5619: gate-redacted.log, failed-gate.json y after-failed-uuid.json (snapshot de las32 tablas). Esta evidencia preserva el fallo, no es un respaldo de release ni prueba de0008 aplicada.

Correccion local posterior: delimitar la expresion IF NOT (CASE ... END) del guard en0008 aun no aplicada; prueba estructural de revision aditiva ampliada y aprobada, Ruff/pip aprobados, PG0 posterior207 aprobadas/84 omitidas/8.18s/una advertencia conocida. No modificar0001..0007 ni helpers protegidos. La correccion necesita ensayo PostgreSQL nuevo; la prueba estructural no demuestra compilacion PL/pgSQL ni comportamiento de triggers. No se renovo el relevo ni se ejecuto otro UUID tras el fallo.

Disponibilidad posterior sin reiniciar origen: API existente /api/v1/health/live200 y ready200 (token de monitor solo en proceso local, no impreso), UI https://localhost:8443 en200. Son procesos existentes con origen0007, no prueba de API/bundle F9 desplegados ni de compatibilidad0008. Sondeo socket8445 agoto timeout y no se considero prueba suficiente; netstat nativo posterior no mostro ninguna entrada TCP8445/cero listeners. No relajar readiness ni arrancar el artefacto nuevo que exige0008 contra0007.

### Recuperacion Puntual Del PID2744 Autorizada

En la siguiente reanudacion con nueva captura explicita, init-dev --check encontro el cluster detenido y el intento de arranque seguro rechazo postmaster.pid inesperado. El driver final-gates no llego a ejecutarse y ambos relevos se revocaron inmediatamente; ningun UUID/PG1/drenaje/release en este intento. Lectura del archivo: PID2744/puerto5432/data local/status ready historico. OpenProcess confirmo PID inexistente (WinError87) y netstat no encontro entradas TCP5432; no se interpreto solo el texto ready como proceso activo.

El titular autorizo expresamente en pregunta visible la copia privada/hash y retirada exclusiva de ese PID huerfano, con revalidacion antes de eliminar y arranque con helper, sin reset/restore ni otros datos/procesos. Copia con ACL privada y authorization.json en LOCALAPPDATA/OCOTE/runtime-diagnostics/07dc3a32-f766-4fe8-bb06-ba411d86d6a7/postmaster.pid.saved; SHA256e9d1280405c718020b0091c2c5883cf770c6809aa2cbcc69f6460fb11f6c4eeb. Ausencia de PID/listener revalidada y bytes/inodo/mtime del archivo comprobados antes de retirar solo postmaster.pid. init-dev y nuevo --check aprobados, base existente conservada, sin seeds/migraciones. No se modificaron scripts ni binarios/otros datos del cluster.

SELECT runtime posterior: head20261125_0007/32 tablas/8 releases/cero UUID/sin mantenimiento; relevo F9 ausente, ambos revocados previamente. API8000 ahora sin listener (a diferencia del200 documentado en el intento anterior); ningun proceso API fue detenido por este intento. PostgreSQL queda activo tras recuperacion. F9 sigue abierta y la correccion CASE de0008 aun necesita reensayo real. Esta autorizacion puntual esta consumida, no habilita retirar otro PID ni renovar DPAPI silenciosamente.

### Ensayo Posterior Con CASE Compilado Y Fixture Corregida

Con nueva captura explicita y precheck aprobado se ejecuto el primer bloque real del driver. Resultado:1 aprobada/1 fallida/una advertencia conocida/9.05s. test_f9_postgres_triggers_constraints_and_privileges aprobo:0008 compilo y se verificaron las protecciones incluidas por ese test; el fallo SQLSTATE42601 anterior queda corregido, sin borrar su evidencia. No extrapolar que todas las APIs/transacciones F9 estan verificadas. test_f9_postgres_upgrade_from0007_noop_empty_and_preserves fallo antes del upgrade0008: INSERT SQL sintetico omitia departments.id, columna UUID sin default servidor (SQLSTATE23502). No es un fallo de preservacion demostrado ni de la migracion0008.

Driver detenido antes de PG1 completo/drenaje/release, ambos relevos revocados en finally. Evidencia privada LOCALAPPDATA/OCOTE/f9-final-gates/5edb7650-9eb3-4f4f-8337-1de3ed87e9e1: stage-summary.json (resumen del resultado, no log bruto) y after-uuid-stage.json (snapshot runtime). Verificado0007/32 tablas/8 releases/cero UUID/sin mantenimiento, API8000 sin listener. PostgreSQL queda activo; ningun otro PID retirado.

Correccion limitada a backend/tests/test_f9.py: fixture suministra uuid4 parametrizado explicito al INSERT de departments, solo en destino UUID; sin defaults nuevos, DDL ni datos en origen. Validacion posterior sin administrador:59 pruebas F9 aprobadas/8 PG omitidas/2.60s, Ruff backend/pip aprobados, diagnosticos del test sin errores. No reensayo PostgreSQL tras revocacion: la preservacion0007->0008/no-op y PG1 completo siguen pendientes.

### UUID Aprobado Y Primer PG1 Completo Fallido

Con nueva captura privada explicita y precheck aprobado, final-gates importo f9_release/f9_local y aprobo el bloque UUID0007->0008->no-op/preservacion mas triggers/constraints/privilegios:2 aprobadas/una advertencia conocida/15.15s. Este resultado confirma la correccion SQL y el UUID explicito de departments del intento anterior, cuya evidencia se conserva. PG1 completo posterior:288 aprobadas/3 fallidas/una advertencia conocida/459.38s. Driver detenido antes de drenaje/release; ambos relevos revocados en finally. No0008 aplicada en origen, no nueva release ni mantenimiento.

Fallos concretos: test_f9_api_template_and_recurrence_are_idempotent_with_technical_actor obtuvo409 en la primera corrida; test_real_audit_and_release_projection_pagination esperaba12 eventos pero recibio21 tras las nueve flags nuevas del fixture; test_real_health_with_runtime_connection esperaba200 contra origen0007 aunque el artefacto exige0008 y devuelve503 correctamente. El log PostgreSQL contiene F9_VERSION_CONFLICT; no atribuirlo a credenciales ni debilitar constraints/ready para obtener200.

Correccion local en services/collaboration.run_schedule: no mutar next_due_at/enabled del schedule antes de los flush intermedios que crean tareas/ocurrencias/cierran job; calcular cursor en variable local y aplicar campos junto con bump antes del guardado final. Dos regresiones puras de cursor/pausa verifican que los guardados intermedios conservan campos/version previos. Test PG de recurrencia conserva diagnostico SQLSTATE/constraint/mensaje primario solo en la prueba UUID, sin ampliar respuesta publica. Auditoria compara cobertura exacta de IDs reales, no conteo fijo; health comprueba503 en origen0007 y200 en fixture UUID0008, sin cambiar produccion. Roles admite ambas revisiones autorizadas antes/despues de release. Estas correcciones aun no tienen reensayo PostgreSQL.

PG0 posterior209 aprobadas/84 omitidas/9.47s, una advertencia conocida Starlette-httpx; Ruff backend/pip check aprobados, sin dependencias nuevas. PostgreSQL sigue activo; init-dev --check aprobado sin arranque/cambios. SELECT runtime posterior0007/32 tablas/8 releases/cero UUID/sin mantenimiento, ambos sellos ausentes y puertos8000/8443/8445 sin listener. Evidencia privada LOCALAPPDATA/OCOTE/f9-final-gates/a0c68cb9-d726-4ec1-9ced-1f550248451d: stage-summary.json (resumen, no log bruto) y after-pg1.json (snapshot runtime, SHA25601ddb0f51e42e83683e585b9d36d70c075fa75d28ba1cf71c2481b475d1f4517). No otro PID retirado ni proceso detenido por este gate.

Comparacion privada posterior con after-uuid-stage.json del intento5edb7650: inventario y filas de las32 tablas identicos, sin secciones de snapshot diferentes; evidencia preservation-check.json junto al resumen a0c68cb9. No sustituye backup/restore de release ni verifica por si sola archivos externos. Metadatos de revision0008: predecessor0007 y18 tablas nuevas. Archivos protegidos sin diferencias Git y diagnosticos de los cuatro Python modificados sin errores. Documentacion:9 documentos/374 enlaces locales/108 anclas/44 bloques/15 JSON-JSONC/14 IDs, sin fallos; diff --check aprobado. Validacion estructural, no prueba de comportamiento PostgreSQL/render ni homologacion.

### Segundo PG1 Completo Con Error De Fixture De Salud

Con otra captura privada explicita y precheck aprobado se ejecuto final-gates en directorio d09e460c-a638-4c79-8fb1-07a1d9fa47fd. Primer bloque UUID0007->0008->no-op/preservacion/protecciones:2 aprobadas/16.54s. PG1 completo:292 aprobadas/1 error de setup/una advertencia conocida/675.99s. Recurrencia/idempotencia/actor tecnico y paginacion de auditoria ya pasan en PostgreSQL real; no repetir ni borrar la evidencia del fallo anterior. La unica prueba no ejecutada fue test_real_health_with_runtime_connection: api importada de test_identity requiere registrar tambien tokens en el modulo receptor. No fue una credencial incorrecta ni un fallo de readiness demostrado. Driver aborto antes de drenaje/release y revoco ambos sellos en finally.

Correccion limitada a tests/test_postgres.py y test_foundation.py: importar tokens explicitamente, agregar rechazo de base UUID aun con head0008 y completar el caso positivo aislado. La prueba PG conserva503 en origen0007, verifica503 de UUID por nombre distinto, despues adapta exclusivamente el nombre esperado a esa UUID mediante monkeypatch del test y exige200/head0008. No cambia router/constante de produccion ni expected_heads; no acepta0007 como ready. Doce casos unitarios de identidad/revision aprobados. --setup-plan resuelve runtime/api/tokens/tmp_path_factory/monkeypatch sin ejecutar cuerpos de fixtures ni conectar como administrador; no acredita el futuro ensayo PG de salud.

PG0 posterior210 aprobadas/84 omitidas/11.77s, una advertencia conocida; Ruff backend/pip check aprobados y diagnosticos de ambos tests sin errores. init-dev --check aprobado/PostgreSQL activo. Snapshot runtime posterior identico al de a0c68cb9 en todas las secciones y filas:0007/32 tablas/8 releases/cero UUID/sin mantenimiento. Ambos sellos ausentes, puertos8000/8443/8445 sin listener. Evidencia privada LOCALAPPDATA/OCOTE/f9-final-gates/d09e460c-a638-4c79-8fb1-07a1d9fa47fd: stage-summary.json (resumen, no log bruto), after-pg1.json y preservation-check.json; SHA256 del snapshot01ddb0f51e42e83683e585b9d36d70c075fa75d28ba1cf71c2481b475d1f4517. No release0008, nuevo backup de release ni otro PID retirado.

Los gates pendientes de ese intento se ejecutaron con otra captura privada explicita, segun el cierre siguiente. Su autorizacion anterior permanecio revocada; no hubo renovacion silenciosa ni reutilizacion F8.

### Cierre F9 Tras La Release0008

El2026-11-26, tras nueva entrada privada visible y precheck aprobado, final-gates ejecuto UUID0007->0008->no-op/preservacion/protecciones:2 aprobadas/13.01s. PG1 final completo294 aprobadas/0 fallidas/0 errores/528.27s, una advertencia conocida Starlette-httpx; health y sus fixtures ya ejecutaron correctamente. Driver informo F9_API_ALREADY_DRAINED: no habia listener8000, no se termino ningun proceso. Release propia bf0b4ae8-d7c4-41d4-aeaf-41f64cc19723, request3b418a71-f8c7-4099-9379-7aef1a497b7e, iniciada06:20:21Z y succeeded06:20:38Z.

Release siguio guia05/seccion7: lock persistente/mantenimiento sin escritores, backup before y restore UUID con ACL/upgrade0007->0008/no-op, migracion origen/no-op/grants runtime/boveda, ledger propio running, backup/restore recorded y transicion propia succeeded/complete/version2/F9_LOCAL_VERIFIED, backup/restore terminal. Los tres restores verificaron boveda y equivalencia semantica del indice historico uq_f8_local_kind sin editar0007. Inventario final head20261125_0008/50 tablas/9 releases terminales (8 succeeded y1 failed historica preservada);18 tablas F9 nuevas vacias/sin seeds, datos/politicas/flags/catalogos/instancia/raiz y ledger historico preservados. Mantenimiento retirado solo tras exito; cero bases UUID restantes, ambos relevos F8/F9 revocados en finally y ausencia verificada.0001..0008 inmutables, no repetir apply0008 ni mas UUID/administracion sin nueva autorizacion/captura privada explicita.

Evidencia privada LOCALAPPDATA/OCOTE/f9-final-gates/4b8ff633-7a73-43f3-af0e-cfb7c29c7b2c/f9-bf0b4ae8-d7c4-41d4-aeaf-41f64cc19723: events.jsonl, artifact-manifest.json, before/recorded/terminal.dump y sus manifiestos, copia master.dpapi privada. SHA256: before46d46fd2948362d7df94cc26b3b059f372709c66244bc5f4932dc8e0e00f334c (212790 bytes); recorded2e9fe9c58ea3b0c4a6df6381d0da7d84c893e62a05e9cb525b8665268e69e243 (374972 bytes); terminala0304eddcdbe254f7e2fb599e4ce0090796e8189b698a6fc8430e8650f8ee7da (374961 bytes). Manifiesto de artefacto eb93e9ccfede54113bbe83fb7f6bb5e94bad727b712a4cb1f8779612441abd94. Verificacion posterior runtime: hashes coinciden, archivos de codigo iguales al manifiesto y preservacion historica aprobada; after-release.json y release-verification.json en directorio padre. Ningun secreto/ciphertext operativo se muestra en chat ni se incorpora al checkout.

Arranque posterior sin PGPASSWORD: API factory actual/PID14084 en127.0.0.1:8000 y Angular21/F9/PID29768 en127.0.0.1:8443, SSL/proxy originales/AUTH_ORIGIN=https://localhost:8443/Secure intactos. Smoke real: live200, ready200 con token de monitor solo en memoria, ready sin token403, UI/login200 y ready por proxy HTTPS200. Main servido SHA256f7794a52a00fef2184828efaef50463727811ff60e486739f4f44148f9317bda; chunk-OIELG25B.js de colaboracion F9 SHA256e9b82d54df9747fb3318358d5c6baff9e4d16945aa694e3b64ff7dfc62ddf2bc, no solo HTML200. Puerto8445 sin listener. Excepcion al certificado autofirmado confinada al cliente diagnostico local; sin cambiar confianza/SSL del navegador ni Secure. runtime-smoke.json conserva resultados sin tokens. Un primer script diagnostico consulto auth_origin en Settings en lugar de AuthSettings y fallo despues de los HTTP correctos; corregida solo la consulta del sondeo y repetido/aprobado, sin cambios de configuracion/servicios ni nueva administracion.

PG0 previo210/84 omitidas/11.77s, Ruff/pip aprobados; Angular186/186/focal11/build421.93kB y visual38 capturas1280/360 CSS/216 solicitudes sinteticas/cero errores previos conservados. Cierre del incremento local autorizado, no homologacion cliente ni evidencia de proveedores/ClamAV/custodia reales: cargas cerradas y configuracion de negocio explicita, sin activar flags F9 ni precargar plantillas/calendarios/datos. Worker preparado para pasada runtime acotada, no daemon instalado ni ejecutado automaticamente por la release. No otro PID retirado ni permiso general de recuperacion; F8 sigue cerrada. F10..F12 requieren nueva autorizacion; wizard/empaquetador despues de F12.

## 22. F10 Autorizada, Ejecucion En Curso

### Cierre F10 Tras La Release0009

**F10 cerrada local/sintetico (2026-11-26).** Tras autorizacion visible y confirmacion del titular de nueva captura sellada, init-dev --check aprobado con cluster activo/sin mutaciones; DPAPI F10 propio validado con2366s restantes, sin reutilizar F8/F9. Driver final-gates en evidencia privada LOCALAPPDATA/OCOTE/f10-final-gates/d40476e1-a44a-4306-a8b2-f7964560a39f: ensayo UUID0008->0009/no-op/preservacion/protecciones **2 aprobadas/12.32s**, PG1 final completo **346 aprobadas/0 fallidas/0 errores**,776.26s, una advertencia conocida Starlette/httpx. Las tres correcciones del intento anterior quedan verificadas en PostgreSQL real; no cambios de codigo durante este intento ni ampliacion de grants.

Solo tras gates verdes, drenaje nativo verificado de API14084, sin PowerShell ni otros procesos terminados, y release2dba12c3-8b0e-4ea5-95c0-99857261562f/requestabb673c7-fb68-42b3-bb25-ecda22b6731e. Inicio17:47:42Z, ledger terminal17:47:59Z y validacion final17:48:05Z; succeeded/complete/version2/F10_LOCAL_VERIFIED. Lock persistente/mantenimiento sin escritores, backup before y restore aislado con upgrade0008->0009/no-op/ACL, migracion origen/no-op/grants runtime/boveda, ledger propio running, backup/restore recorded, transicion propia terminal y backup/restore terminal. Los tres restores verificaron boveda y equivalencia del indice historico uq_f8_local_kind sin alterar revisiones aplicadas.

Inventario final real **head20261126_0009/58 tablas/10 releases terminales** (9 succeeded y1 failed historica preservada); ocho tablas F10 nuevas vacias/sin seeds. Datos/politicas/flags/catalogos/instancia/raiz, originales/historia/fotos y ledger anteriores preservados contra el snapshot previo de esta release. Mantenimiento retirado solo tras exito; cero bases UUID restantes, relevos F8/F9/F10 revocados en finally y ausencia verificada por runtime.0001..0009 son ahora inmutables: no repetir apply0009 ni mas UUID/administracion sin nueva autorizacion y captura privada visible explicita, nunca renovar silenciosamente/reutilizar sellos.

Evidencia privada de release en subdirectorio f10-2dba12c3-8b0e-4ea5-95c0-99857261562f: events.jsonl, artifact-manifest.json, before/recorded/terminal.dump y sus manifiestos, copia master.dpapi privada. SHA256: before6bdf49ac961778d0cbe122439680afc2fd5b2ac666c7da8aac17022a943ca792 (375662 bytes); recordedf4886a7a7c7db93d721a38c4810701a3e5dcbc84e0dcddadac50bb0bc96955f6 (439579 bytes); terminalbfdd31185554da161f57ff583d7956837c5bb224fa823229e05d9707aaebf7d7 (439564 bytes). Manifiesto663ca23c35da0a34c328840dbea48b2b8fdb705d1292d86bd502b8dbf2910128. En el padre: migration-protections.txt, pg1.txt, release.txt, stage-summary.json, release-verification.json, snapshot-serialization-check.json, ui-bundle-before-release.json y runtime-smoke.json. Hashes de dumps/artefacto verificados despues de release; ninguna credencial/ciphertext operativo en chat o checkout.

La comparacion diagnostica inicial entre hash runtime del intento anterior y before administrativo dio desigualdad; no era prueba comparable entre roles/representaciones. Comprobacion posterior sin administrador: runtime UTC produce853ad7515140893547a2f9c32161d45f88363e3196b42513b0da4d8eabacd4bc; representado en America/Mexico_City coincide exactamente con snapshot terminal administrativo2b0128699f346769e399ab827ac318b56230f5327b787533c7de8ee37132249f. Cambios de sesion en transacciones revertidas, sin alterar zona RN-07 ni configuracion. No se afirma comparacion de filas de un snapshot completo inexistente del intento anterior; la preservacion de esta release se verifico antes/despues con misma conexion/representacion.14 archivos protegidos presentes en manifiesto F9 (revisiones/logos) comprobados sin diferencias, sin afirmar cobertura de helpers no incluidos en aquel manifiesto.

API actualizadaPID31956 en127.0.0.1:8000 arrancada sin PGPASSWORD. Smoke real: live200, ready200 con token de monitor solo en memoria y ready sin token403. Angular21/F10 sigue en https://localhost:8443 con SSL/proxy originales/AUTH_ORIGIN/Secure intactos: login200, ready por proxy200, main200/SHA25640851370695769479a23d0fbc6d2ba2924d524353ad85d58e9f05d9a2645eace; administracion/notificaciones/chunk-MCAWI5OG.js200/SHA2561dc88c23e0e5d37542263e5ff147fb2fa9fb4d2b56fc507e0415b8e575864078 y mi-actividad/chunk-D7CEBTJP.js200/SHA2561e931f25773e1a1d19ce6165cc20d6bd41d61a3e804c4cc5a9aedbfd1c6bc9a6. No solo HTML200;8445 cerrado. Excepcion al certificado autofirmado confinada al cliente diagnostico loopback, sin modificar confianza del navegador/SSL/Secure. Primer sondeo fallo por importar AuthSettings desde config; corregido solo el import a security y repetido/aprobado sin cambiar aplicacion ni administracion.

PG0 previo **252 aprobadas/94 omitidas**,18.19s, Ruff/pip aprobados; Angular **192/192 ChromeHeadless**, build431.22kB y visual38 capturas1280/360 CSS/78 solicitudes sinteticas/cero errores conservados. Worker propio preparado para pasada runtime acotada, no daemon/scheduler instalado ni ejecutado automaticamente; flags/proveedores/destinatarios no activados o precargados por release. Cierre del incremento local autorizado, no homologacion cliente/SMTP/Slack/Teams/Telegram/ClamAV/custodia reales; cargas cerradas. F8/F9 permanecen cerradas, **F11..F12 bloqueadas** y Setup Wizard/empaquetador in-house diferidos al cierre posterior a F12. Estados previos de F10 siguientes son historicos en lo sustituido por este cierre; se conserva el intento fallido y sus correcciones.

Validacion documental de cierre aprobada: **nueve documentos/398 enlaces locales/132 anclas**, fences y JSON/JSONC correctos, git diff --check limpio. Evidencia final en documentation-validation.json junto a los gates; comprobacion estructural que no sustituye PG1, smoke runtime ni homologacion externa.

### Ensayo PostgreSQL F10 Bloqueado Antes De Release

Captura privada visible F10 confirmada por el titular y consumida por `tools.f10_local final-gates`; no renovacion ni reutilizacion. Preflight init-dev --check aprobado con cluster ya activo. Evidencia privada LOCALAPPDATA/OCOTE/f10-final-gates/30d34f57-500a-40fa-ac91-88a169b69fdb: migration-protections.txt, pg1.txt, stage-summary.json y after-aborted-pg1.json.

- Ensayo aislado UUID0008->0009/no-op/preservacion y protecciones de version/auditoria/privilegios: **2 aprobadas**,29.45s. No altera el origen ni acredita cierre de F10.
- PG1 completo: **342 aprobadas/3 fallidas**,881.35s, una advertencia conocida Starlette/httpx. Fallos: expectativa literal Cache-Control privada frente al no-store impuesto por middleware; FOR UPDATE sobre transactional_outbox append-only sin privilegio UPDATE; expectativa historica head0008 del test de salud frente al artefacto0009. `release_started=false`: no drenaje, backups de release ni aplicacion0009.
- Driver revoco F8/F9/F10 en finally; verificacion runtime posterior: **head0008/50 tablas/9 releases**, cero UUID, sin mantenimiento y tres sellos ausentes. API14084 preservada, live/ready200 reales y ready403 sin token. Snapshot SHA256 posterior6e55716debe8dcce6ead5be98c53d9c10687172630296b622f1abe56f0a43a39; no hash afirmado como comparacion de datos con una captura previa inexistente de este intento.
- Correcciones locales: se retira exclusivamente el bloqueo de fila del evento append-only, conservando bloqueo SKIP LOCKED de la regla y dedup unica; sin ampliar grants, mutar outbox ni tocar migraciones0001..0008. Nueva regresion SQL verifica esa separacion. Test de feed valida no-store efectivo/no-referrer/nosniff; readiness usa expected_heads del artefacto en vez de0008 literal. Enfocadas40 aprobadas/17 omitidas, Ruff limpio; PG0 completa actualizada **252 aprobadas/94 omitidas**,18.19s, Ruff/pip limpios. Angular192/build431.22kB/visual38 previos conservados; no cambios frontend en estas reparaciones.

F10 **abierta/no migrada/no cerrada**. Las correcciones requieren repeticion real de ensayo/PG1 y release solo tras exito; nueva captura privada visible F10 explicita necesaria porque el relevo consumido esta revocado, sin renovacion silenciosa ni secreto por chat. Tras informar fallos, limpieza y correcciones, el titular autorizo expresamente mediante pregunta visible una nueva captura F10 para repetir UUID/PG1 y release condicionada a exito, revocacion finally; abrir la tarea no acredita aun credencial sellada ni PG1 aprobado. No reiniciar API0009 contra origen0008 ni ejecutar worker F10 aun. F11..F12 bloqueadas; Setup Wizard/empaquetador in-house diferidos a despues de F12. Estados de captura/PG pendientes de los avances anteriores son historicos en lo sustituido por este intento; los invariantes permanecen.

Autorizacion expresa del titular2026-11-26: implementar/verificar RF-21/22/26 solo feeds/32 sobre F9 cerrada. Alcance SMTP/Slack/Teams/Telegram, bandeja/reglas/preferencias/umbrales BD y feeds firmados; sin SMTP HTTP alternativo/Discord/Google Chat/sync F11. RN-08..10/13/18 y D11/D13/D15, controles de seguridad/roles/alcance/concurrencia/auditoria vigentes. Wizard/empaquetador in-house diferidos al cierre posterior a F12; F11..F12 siguen bloqueadas. No ampliar ni renovar excepciones D06/D07 por esta acta.

Origen autorizado0008/50 tablas/9 releases terminales, datos/flags/politicas/raiz/historia preservados;0001..0008 y helpers anteriores/scripts/logos/locks inmutables.0009 propuesta aditiva con ocho tablas (58 despues de aplicar, no instaladas aun), reutiliza boveda AES-256-GCM/outbox y agrega distribucion/entregas idempotentes. Flags notifications/email_notifications/corporate_messaging/calendar_feeds apagados por ausencia, activacion explicita en Modulos; no seeds, proveedores o destinatarios inventados. Secretos write-only/pruebas vivas contra destino/audiencia confirmados; mocks no homologan proveedor. Contratos SDD F10 gobiernan endpoints/campos/dedup/quiet hours/DST/feeds/SSRF/TLS.

### Avance Tecnico F10 Previo A Administracion

Implementacion en codigo: revision20261126_0009/ocho modelos sin seeds, contratos tipados, servicios/API/bandeja/preferencias/reglas/conectores/feeds, transporte SMTP/HTTP y worker runtime acotado. Angular agrega Mi actividad y Administracion/Notificaciones, reautenticacion/versiones/409, formularios SMTP/Slack/Teams/Telegram y capacidad de feed de una sola presentacion. Prueba no activa, edicion invalida prueba y activacion exige la misma revision aprobada en10min. AES-256-GCM write-only, IP/DNS fijados/TLS/CA, mensajes externos genericos y secretos fuera de proyecciones/historia; proveedores reales sin configurar/homologar.

Verificaciones locales2026-11-26, sin captura administrativa ni conexiones PG de ensayo:

- PG0 completa: **251 aprobadas/94 omitidas**,35.89s, una advertencia conocida Starlette/httpx; Ruff y pip check limpios. F10 focal39 aprobadas/10 escenarios PostgreSQL omitidos; fixtures de esos escenarios resueltos mediante setup-plan sin ejecutarlos. SMTP TLS/orden/pinning, DST, HMAC/iCal, filtros de alcance, leases/fencing/backoff con dobles, captura/TTL/no renovacion/revocacion y preservacion de release verificados localmente; no sustituyen PostgreSQL real.
- Angular completa: **192/192 ChromeHeadless**, build AOT **431.22kB iniciales**, sin error. Se corrigieron tres usos DatePipe de valores Row desconocidos detectados por AOT; 409 conserva/bloquea borrador y los campos secretos se limpian al destruir el editor.
- Visual aislado: **38 capturas a1280/360 CSS**,78 peticiones sinteticas interceptadas/cero errores. Bandeja/preferencias/feeds/capacidad sintetica, cuatro formularios de proveedor/prueba/historial, reglas/actores, colaborador y modulos apagados; dimensiones/imagenes/campos secretos vacios/409 comprobados. Artefactos fuera del checkout en TEMP/ocote-f10-visual-jlKdCj/results.json e imagenes; preview8445 detenido. El primer intento del helper fallo por selector mal escapado, corregido antes de este resultado; no hubo llamadas a proveedores/origen.
- `tools.f10_local` usa contexto DPAPI propio/TTL60min y rechaza renovar sellos existentes; final-gates ordena primero UUID0008->0009/no-op/preservacion/protecciones, luego PG1 y solo despues drenaje Win32 verificado/release. Revoca F8/F9/F10 en finally. `tools.f10_release` exige origen0008/50 tablas/9 releases terminales, tres backups/restores UUID y preservacion/no-op/grants/boveda/raiz; no ejecutado. `tools.f10_worker --mode recurrence` conserva recurrencia en head0009 sin editar el helper F9; no se ha ejecutado ningun worker F10 en origen0008.

Validacion documental previa aprobada: nueve documentos/382 enlaces locales/116 anclas, fences y JSON/JSONC sin errores, git diff --check limpio. Comprobacion estructural, no prueba de comportamiento PostgreSQL. Preflight `init-dev --check` aprobado sin instalar/migrar/sembrar; cluster18.4/base exacta accesible, propiedad Win32 de API14084 verificada sin detenerla,8445 cerrado y ausencia de los tres relevos F8/F9/F10 confirmada antes de preparar la tarea visible F10.

Pendiente bloqueante: nueva captura privada visible `OCOTE F10: credencial administrativa`, sin secreto por chat ni renovacion/reutilizacion. Despues ensayo UUID/protecciones, PG1 completo y release guia05/seccion7; si falla se revocan relevos y se conserva evidencia/mantenimiento cuando proceda, sin otro PID retirado ni reintento silencioso. Aun no hay DDL0009 ni inventario58 instalado. Reinicio API8000 sin PGPASSWORD/UI8443 SSL/proxy originales/salud200 y8445 cerrado son gates posteriores. F10 sigue abierta; no homologacion cliente/proveedor/ClamAV/custodia, cargas cerradas, F11..F12 bloqueadas y wizard/empaquetador posterior a F12.

## 23. F11 Autorizada: Inicio Y Dependencias

La autorizacion F12 posterior se registra en [acta24](#24-f12-autorizada-en-dos-cortes-2026-11-26); no reabre F11 ni modifica sus evidencias.

Decision posterior visible del titular: **autoriza excepcion minima Python SSO** en pyproject.toml/requirements.lock, sin cambiar pins previos y solo dependencias indispensables con hashes. Conflicto de pins requiere otra decision; no excepcion para package-lock, migraciones0001..0009, helpers/scripts/logos. Revision publica inicial: Authlib1.9.10/BSD-3-Clause, python3-saml1.16.0/MIT y ldap3 2.9.1/LGPLv3; proyectos no archivados/con actividad2026 y consulta OSV sin avisos para candidatos, no auditoria de seguridad completa ni homologacion. Estables SAML/LDAP antiguas: compatibilidad/imports/protocolos deben probarse antes de aceptar. Resolucion conservadora primero en dry-run; instalar solo tras fijacion de hashes y sin desplazar pins existentes. Esta decision sustituye la necesidad de excepcion pendiente descrita en el bloqueo inicial inferior; F11 aun no implementada ni migrada.

Avance inicial F11, no cierre: lock conserva **47 pins previos** y agrega Authlib1.9.10/isodate0.7.2/joserfc1.8.0/ldap3 2.9.1/lxml6.1.3/pyasn1 0.6.5/python3-saml1.16.0/xmlsec1.3.18 con hashes. Instalacion solo wheels/require-hashes/no-deps aprobada, pip check limpio; PKCE S256, enlace XML nativo y escape/TLS LDAP verificados sin proveedor real. pip-tools7.5.2 del entorno es incompatible con pip26.3: fallo antes de resolver; compilacion aislada temporal con pip25.3/pip-tools7.5.2 fuera del checkout, sin actualizar herramientas/pins de la aplicacion. Una comparacion contra salida de terminal truncada fue descartada; comparacion final contra lock Git completo47/47 sin cambios.

Nucleo aislado en core/federation.py e integration_security.py, todavia sin rutas/flags habilitables: validacion OIDC con PyJWT/Authlib, SAML con OneLogin/XMLSec, correlacion browser-bound como primitiva, filtros LDAP escapados; generacion/HMAC/scopes/expiracion/CIDR de keys y firmas webhook de bytes exactos/ventana5min. **35 pruebas focales aprobadas**, incluido SAML realmente firmado y manipulado, sin asignar rol/departamento desde claims ni emitir sesiones. Primera positiva SAML detecto requisito por defecto de AttributeStatement; se permite NameID persistente firmado sin atributos, conservando ambas firmas/audience/destino/correlacion/expiry. No hay replay persistente, LDAP bind/red, callbacks, vinculacion, sesiones, servicio API, trabajadores ni UI F11 implementados aun. PG0 completa **287 aprobadas/94 omitidas**,13.30s, Ruff/pip limpios;11 advertencias de dependencias, no ocultadas. No PG1 F11 por estos resultados.

Inventario afinado antes de DDL: integration_configs/integration_health_checks/job_runs existentes se reutilizan. Nueve adiciones propuestas en arquitectura para identidades/correlacion/replay/keys/vinculos/inbox/suscripciones/entregas/intentos:67 tablas proyectadas tras0010, no instaladas. Finalizacion SSO same-origin separada de callback para conservar SameSite=Strict; sin sesion concedida solo por callback. No captura/UUID/release/reinicio de servicios F11; head conocido0009/58 tablas/10 releases permanece como origen, sin nueva medicion runtime afirmada.

Avance posterior parcial: modelos/schemas/0010 implementados en codigo, sin aplicar. Cadena Alembic unica0010/diez revisiones, nueve tablas nuevas y campos de sesion federada nullable; guards/auditoria/grants/FK/indices/no seeds y downgrade rechazado comprobados solo estructuralmente, no semantica PG. Se conservan funciones/triggers F8 y expresiones previas de checks de integraciones mediante pg_get_expr; guardas de intentos/replay/terminales sin aceptar NULL como exito. Se corrigio confusion inicial entre uuid.UUID y tipo PG en arrays antes de importar modelos; nueve modelos importables/Ruff limpios. No SQL ejecutado contra origen por este avance.

Transporte HTTPS comun extendido compatiblemente con CA publica PEM y retorno3xx explicito sin seguimiento para worker futuro; F8 conserva rechazo3xx por defecto.15 pruebas de storage/DNS F8 aprobadas/1 omitida, sin proveedor real. Authlib sobre transporte fijado a token endpoint, PKCE S256/JWKS separado, sin reenviar auth al JWKS/retener refresh IdP. LDAP con ldap3 IP fijada/CA requerida/SNI y hostname aprobado verificado antes de bind, referrals off, STARTTLS sin downgrade, busqueda unica/size2/filtro escapado y UUID entryUUID/objectGUID estable. DevOps verifica repo/ID con API, deriva URL y autentica eventos GitHub HMAC/GitLab token nativos, proyectando solo datos permitidos; inbox persistente aun no conectado. OSV puntual para las ocho versiones nuevas sin avisos, no garantia de ausencia de vulnerabilidades.

Servicios/rutas minimos: configuracion administrativa versionada/reautenticada/write-only con secreto omitido preservado y guardado identico no-op; cambios reales invalidan prueba/activacion. Emision/listado/revocacion de keys, HMAC con pepper en boveda, versiones delegante/principal, CIDR/rate explicito en BD y alcance actual intersectado; falta rotacion/listado de principals F11 y gates PostgreSQL. API tecnica solo GET/POST tasks y GET/PATCH tasks/id; filtro de departamentos+propietario antes de paginar y comandos existentes con actor_service_id, sin movimientos/cierres/reprogramacion/refresh/evidencia. Registro de rutas no reinicia servicio activo ni habilita flags ausentes del registro instalado. Test readiness actualizado a head real0010 conservando0009 como rechazo; no se miente sobre compatibilidad del origen.

PG0 completa posterior a servicios de keys: **318 aprobadas/94 omitidas/12 advertencias/28.70s**, Ruff/pip/diff limpios. Tras registrar rutas minimas: **100 pruebas F11+foundation aprobadas**,11.59s,12 advertencias, Ruff limpio; global posterior a rutas pendiente. Primer test de rutas se corrigio para OpenAPI diferido y JSON obligatorio del middleware, sin rebajar415 ni ampliar API. SSO callback/finish/bind/JIT/emergencia/revocacion federada, pruebas/activacion de conectores, enlaces/inbox persistentes, subscriptions/worker/replay, UI Angular y ensayos/gates finales aun pendientes; F11 no completa. No captura F11/UUID/PG1/release/arranque nuevo ni proveedor real; API8000/UI8443/SSL/origen/Secure sin cambios y sin nueva medicion de salud afirmada. F12 bloqueada/wizard posterior a F12.

Avance SSO transaccional posterior, parcial: start same-origin crea transaccion5min y contexto nonce/PKCE/request_id cifrado en boveda; cookie browser-bound Strict/HttpOnly/Secure. Callback OIDC/SAML valida fuera de transaccion de dominio y revalida revision/estado/flags al retomar; registra identidad estable/replay, nunca sesion. Form SAML maximo1MiB/dos campos unicos/solo callback UUID canonico, otros POST siguen JSON; redireccion303 solo UUID/no-referrer y queries SSO redactadas. LDAP usa la misma correlacion/cookie y fallos consumen el intento; limpieza del material tras bind. Firmas/issuer/audience/correlacion y auth_time/AuthnInstant reciente30s obligatorios, no solo prompt/ForceAuthn.

Finish same-origin exige prueba del navegador/estado verified y consume una vez; vinculo explicito requiere prueba local al iniciar y misma identidad local al terminar. Login solo con issuer+subject ya vinculado, sin email auto-link ni JIT aun. Sesion OCOTE usa emision/cookies/CSRF existentes, conserva metadatos/deadline federado en refresh y revalida vinculo/proveedor/usuario/alcance; no extiende ventana IdP. Listado propio filtra antes de paginar; administrador consulta/gestiona global. Revocar vinculo reautenticado/versionado cierra solo refresh asociados, no sesiones locales/otros vinculos. Todo en codigo/dobles, sin IdP real ni PostgreSQL F11.

Gate actualizado despues de callbacks/vinculos: **77 F11 focales aprobadas**; PG0 completa **331 aprobadas/94 omitidas/12 advertencias/30.56s**, Ruff/pip/diff limpios. Dos fixtures nuevos corregidos (request_id UUID y contrato real cookie_session/TokenService.check_csrf), mas formato/Operation IDs separados GET-POST; no se debilito produccion para los dobles. Sesion local sin consultas federadas adicionales y refresh sin ampliar deadline cubiertos. Estas cifras sustituyen los resultados parciales anteriores, no acreditan JIT/emergencia/activacion/UI/worker/semantica PG ni cierre F11. Sin captura/UUID/PG1/release/reinicio ni nueva medicion runtime;67 siguen proyectadas,58 conocidas en origen0009.

Avance posterior SSO/JIT y administracion: principals F11 y rotacion de keys revoca-inserta en la misma transaccion/sin ampliacion de scopes/departamentos/rate/CIDR. JIT solo atributos nombrados explicitamente, email OIDC verificado y perfil minimo cifrado en version2 del contexto; mapeo unico lider/colaborador/departamento activo, correo ya existente exige vinculo, sin privilegio automatico. Prueba SSO exige administrador reautenticado, password de emergencia local y confirmacion explicita de ventana/revocacion; callback/finish del mismo actor/navegador registra health check sin usuario/sesion ni activacion. Prueba ligada a revision/configuracion/token_version de emergencia; activacion separada revalida prueba exacta<=10min y emergencia activa/no bloqueada. Fallo registra resultado fijo sin secretos; ausencia/cambio de transaccion/revision tras red se rechaza401.

Avance DevOps persistente: ramas exactas GitHub/GitLab ademas de issues/PR-MR/commits, inventario repo/ID verificado y URL derivada/codificada, sin aceptar URL suministrada por proveedor. GET/POST enlaces y baja logica versionada; permiso/alcance vigente de tarea antes de red y revalidacion actor/token_version/tarea/conector despues de commit, sin editar hechos de tarea. Inbox nativo autentica primero, dedup delivery/hash/rechaza colision, rate serializado y proyeccion allowlist append-only; ningun evento externo mueve/cierra/reprograma. Pruebas administrativas de repositorios y ping webhook sintetico firmados fuera de transaccion, resultado duradero/revision y sin activar; dobles prohiben acceso ORM entre commit y red para detectar aperturas implicitas por expire_on_commit.

Avance webhook saliente: suscripcion administrativa explicita responsable/eventos/departamentos/base/max_delay/max_attempts, consulta paginada de entregas/intentos sin cuerpo/secreto; replay idempotente nuevo ligado, evento/cuerpo originales conservados y terminal anterior intacta.0010 no aplicada incorpora max_delay_seconds300..86400 sin modificar revisiones anteriores. Worker proyecta IDs/tipo/version/instante desde outbox existente, filtra alcance antes de limitar, no copia payload arbitrario; lease90s/intent append-only/fencing, resultado ambiguo si vence lease incluso tras respuesta2xx y reintentos408/429/5xx/transporte con jitter/Retry-After acotado. Rate por conector suma intentos y reservas con bloqueo; cambio de contexto cancela pendiente, nunca afirma exactly-once. `tools.f11_worker --help` aprobado sin conectar BD; pasada acotada requiere head0010/runtime/principal con notifications:dispatch y modulos habilitados. No daemon ni pasada real ejecutados.

Gate actualizado tras esos incrementos: **147 F11 focales aprobadas**; PG0 completa **401 aprobadas/94 omitidas/12 advertencias/14.83s**, Ruff/pip/diff limpios. Sustituye cifras parciales anteriores, no es PG1/IdP/proveedor real ni homologacion. Se corrigieron formatos locales, contrato de Email sin agregar dependencia y un anclaje temporal de test que rompio recoleccion, retirado/revalidado; no se debilitaron contratos. UI21, compatibilidad operativa de workers F9/F10 sobre0010, herramientas de gates/release/visual y pruebas PostgreSQL siguen pendientes; flags aun no habilitables. No captura F11/UUID/PG1/release/reinicio ni nueva medicion runtime;67 proyectadas,58 conocidas en origen0009,47 pins previos y ocho adiciones autorizadas conservados.

### Avance UI Y Reparacion Visual F11 (2026-11-26)

Estado parcial posterior a los antecedentes anteriores: UI21 de login/discovery SSO, LDAP efimero/retorno browser-bound y finish login/bind/probe separado; perfil con vinculos reautenticados/versionados; administracion lazy con conectores tipados, JIT limitado, repositorios, principals/keys, suscripciones/entregas/intentos/replay; trazabilidad por tarea con catalogo minimo por alcance. Sesion/Web Locks/cookies/CSRF/origen y409/descarte preservados; editor de secreto PEM multilinea sin trim/limpieza y secreto de key una vez en codigo/pruebas. Backend agrega discovery/status minimos, proposito de finish estricto, catalogo DevOps por tarea/inbox admin y proyeccion de intentos sin lease token. No altas/rotaciones/activaciones operativas ni proveedores reales ensayados por estas pruebas.

Evidencia previa a esta reparacion focal: **152 F11 focales**, PG0 completa **406 aprobadas/94 omitidas/12 advertencias/33.94s**, Ruff/pip aprobados; Angular **213/213 ChromeHeadless**, build inicial **432.79kB**, focal UI/editor/sesion/F10 **53/53**. Ocho404 sinteticos de configuration en guardas historicas F4 sin doble de API, no API real. Estas suites/build no se repitieron por cambiar exclusivamente el driver/documentos. Sustituye cifras parciales anteriores, sin afirmar semantica PostgreSQL/homologacion.

El titular autoriza retomar exclusivamente `backend/tools/f11_visual.cjs` y estos nueve documentos, sin powershell.exe/BD real/captura administrativa/UUID/PG1/release/reinicio de8000-8443. Primer reintento corrige selector CDP de suscripcion mediante helper serializado; alcanza31 capturas y detecta doble de catalogo DevOps con repositories anidado en vez de proyeccion minima superior. Segundo cambio corrige solo ese doble, sin modificar aplicacion. **Matriz visual aislada aprobada:68 capturas (34 por ancho1280/360 CSS),142 peticiones API interceptadas/cero errores/sin desbordamiento horizontal**, imagenes decodificadas/fuentes/animaciones esperadas y passwords vacios. Incluye login/LDAP/probe/perfil, seis conectores/editores/JIT/repositorios/checks/inbox,409, principals/keys/identidades/suscripciones/entregas/intentos/replay, tarea, denegacion colaborador y modulos apagados. Revisa visualmente muestras de conectores/rotacion360 y tarea1280; no acredita todos los flujos operativos ni emision real de secretos, ni todos los formularios internos JIT/repositorios.

Evidencia sintetica privada fuera del checkout: `%TEMP%/ocote-f11-visual-DD4ueb/results.json` y capturas PNG; intento anterior conservado en `ocote-f11-visual-yNzI4K/failure.json`. Preview exclusivo `https://localhost:8445` sirve build existente con certificado/clave efimeros solo en memoria; API totalmente interceptada/sin proxy y red externa bloqueada. Perfil Chrome desechable/finally de cierre, **8445 cerrado confirmado despues del ensayo**. No conexiones PG ni cambios/reinicios/salud nueva de API8000/UI8443; SSL/AUTH_ORIGIN/Secure intactos. Captura administrativa/UUID/PG1/release siguen bloqueados por compatibilidad workers/herramientas/gates/semantica PG pendientes; flags no habilitables,67 tablas proyectadas y origen conocido0009/58 tablas/10 releases preservados. No homologacion por mocks.

### Recuperacion De Preparacion F11 Tras Interrupcion (2026-11-26)

Retoma acotada solicitada por el titular: inspeccionar disco/Git/procesos/residuos, terminar guarda0010 y dejar lista la tarea visible, sin migracion/release hasta nueva captura sellada. Worktree previo preservado, incluidos herramientas/pruebas F11 y `.vscode/tasks.json`; sin reset/checkout/commit ni tocar helpers/migraciones aplicadas.111.54GiB libres, sin index.lock/mantenimiento/perfiles Chrome F11 residuales; procesos estables identificados como API/UI existentes, sin comandos F11 antiguos detectados. Un sello F10 residual358 bytes fue detectado por preflight y revocado mediante f11_local revoke, sin descifrarlo/reutilizarlo/renovarlo; sellos F8/F9/F10/F11 ausentes confirmados. Evidencia historica y raices DPAPI de instancia conservadas.

[Worker F11](../backend/tools/f11_worker.py) ahora exige identidad ocote_runtime/head20261126_0010 antes de despachar webhooks/notifications/recurrence, ademas de revalidar cada pasada de recurrencia. Servicio compartido de notificaciones conserva0009/0010 y controles de principal/scopes; helpers historicos intactos. Doce regresiones adicionales rechazan0009/0008/head ausente en cada modo antes del despacho y comprueban dispose. Validacion focal **26 aprobadas/3 advertencias/6.86s**; PG0 completa actualizada **432 aprobadas/103 omitidas/12 advertencias/19.57s**, Ruff backend/pip/JSONC de tarea/diff aprobados. Las pruebas PG siguen omitidas; no es semantica PostgreSQL ni homologacion. No cambios frontend: Angular213/213/build432.79kB/visual68-142 previos conservados, sin repetirlos.

Preflight local Win32 posterior aprobado: API127.0.0.1:8000/PID31956 de este checkout verificada sin detener,8443 abierto/8445 cerrado. `bash scripts/init-dev.sh --check` devuelve **Cluster is stopped**;5432 sin listener. No se arranco PostgreSQL ni retiro postmaster.pid/restauro datos, y no hubo consultas de catalogo ni comprobacion nueva de UUID/head/tablas/releases. Ultimo origen verificado20261126_0009/58 tablas/10 releases, F8/F9/F10 permanecen cerradas;0010 sin aplicar/67 proyectadas. No afirmar salud nueva de API/UI ni cierre F11 con PostgreSQL detenido.

Tarea **OCOTE F11: credencial administrativa** de [tasks.json](../.vscode/tasks.json) validada: proceso Python directo/authorize/contexto F11 DPAPI/TTL60min, terminal visible/enfocada/dedicada/sin eco, PGPASSWORD vacio y getpass fail-closed ante terminal no interactiva o advertencia. No lanzada/no captura nueva. Resolver primero arranque seguro/gates antes de consumir TTL; no permiso para retirar otro PID ni reusar un sello. UUID/PG1/release pendientes hasta captura nueva explicita; sin reinicio8000-8443, sin powershell.exe. F12 bloqueada, Setup Wizard/empaquetador in-house posteriores a F12.

### Arranque Seguro F11 Rechazado Por PID (2026-11-26)

El titular autoriza exclusivamente init-dev/--check y verificacion del origen, sin retirar PID/restaurar datos/powershell.exe; captura solo tras nuevo aviso de lista y ejecucion propia visible. `bash scripts/init-dev.sh` devuelve **Unexpected postmaster.pid in a stopped cluster**; el `&&` impide ejecutar el check posterior. Lectura del archivo registraPID13440/puerto5432; OpenProcess con consulta limitada falla WinError87 (proceso inexistente), y5432 sin listener. Archivo conservado sin edicion/retirada; no arranque alternativo, initdb/reset, restore ni procesos terminados. Este permiso no sustituye la prohibicion de retirar el PID, y permisos historicos para otros PID no son reutilizables.

Preflight F11 sin BD posterior aprobado: captured=false/sellos F8-F11 ausentes/API31956 verificada/8443 abierto/8445 cerrado. No tarea lanzada ni sello F11 nuevo, UUID/PG1/migracion/release/reinicio8000-8443. Sin acceso SQL, no se revalidaron head/tablas/releases/bases UUID; ultimo estado verificado20261126_0009/58 tablas/10 releases/cero UUID, mantenimiento ausente en la inspeccion de recuperacion previa. F11 sigue parcial/bloqueada hasta resolver el arranque con autorizacion puntual; no declarar lista la captura operativa ni cierre. F8/F9/F10 cerradas, F12 bloqueada y Setup Wizard/empaquetador in-house posteriores a F12.

### Recuperacion Puntual PID13440 Y Captura F11 Lista (2026-11-26)

El titular autoriza excepcion exclusiva para respaldar postmaster.pid con hash/ACL privada, verificar en ese momento PID13440 inexistente y5432 sin listener, retirarlo solo si sigue huerfano y ejecutar init-dev/--check; sin powershell.exe/restore/migracion/release/captura automatica. Autorizacion **consumida**, no valida para otro PID/archivo/reintento destructivo. Evidencia fuera del checkout: `LOCALAPPDATA/OCOTE/runtime-diagnostics/41a5f3c7-bd55-4f9e-bb96-53a672591da9`, archivos postmaster.pid.backup/before.json/removed.json con ACL privada aplicada y verificada por APIs Win32. SHA256 del original/copia: `6536a9e89ebb2ab959a2a4a3129c5f27bdd634cb829016a95e70dbdab1302a3c`.

Dos comprobaciones nativas aprobadas antes/despues del respaldo: OpenProcess limitado para13440 fallaWinError87; GetExtendedTcpTable IPv4/IPv6 sin listeners5432. PID/puerto/directorio del archivo coincidentes con la excepcion, inode/tamano/mtime/contenido y copia/hash sin cambios revalidados inmediatamente antes de retirar solo ese archivo. Sin otros archivos de cluster editados manualmente ni procesos terminados. `bash scripts/init-dev.sh` y su `--check` posterior aprobados: PostgreSQL18.4 activo127.0.0.1:5432, ocoteAppDatabase ya existente/sin migraciones/seeds/restore. Esto sustituye exclusivamente el bloqueo de arranque anterior, no cierra F11.

Consulta posterior con **ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK** confirma **head20261126_0009/58 tablas/10 releases terminales (9 succeeded/1 failed historico), cero bases UUID y sin mantenimiento**. Primer comprobador aborto por representacion inet127.0.0.1/32, no diferencia de origen; corregida solo la proyeccion SQL a host(inet_server_addr()), nueva comprobacion completa aprobada sin escribir datos. No credencial administrativa/PGPASSWORD usados en esa consulta. Preflight F11 aprobado: sellos F8/F9/F10/F11 ausentes/API31956 verificada/8443 abierto/8445 cerrado; sin reiniciar API/UI ni nueva afirmacion de salud HTTP.

Tarea **OCOTE F11: credencial administrativa** nuevamente validada JSONC/proceso Python directo/terminal visible-enfocada-dedicada/sin eco/PGPASSWORD vacio: **lista pero no lanzada**. Esperar que el titular la ejecute en VS Code y confirme sellado; sin captura/UUID/PG1/migracion/release ni renovacion/reutilizacion de sellos en este paso. Suites previas432 PG0/103 omitidas/Ruff/pip,152 F11 focales y26 helper/guarda, Angular213/build432.79kB/visual68-142 conservadas; no se repitieron por esta recuperacion operativa. F8/F9/F10 cerradas, F11 parcial/head0010 no aplicada/67 tablas proyectadas, F12 bloqueada y Setup Wizard/empaquetador in-house posteriores a F12. Evidencia/ensayos sinteticos no homologan proveedor/cliente ni sustituyen PG1.

### PG1 F11 Bloqueado Y Correcciones Locales (2026-11-26)

Tras confirmacion explicita del titular de captura sellada en `OCOTE F11: credencial administrativa`, el driver propio ejecuto primero UUID0009->0010/no-op/preservacion/protecciones: **2 aprobadas/4 advertencias/28.41s**. PG1 completo termino con **528 aprobadas/7 fallidas/12 advertencias/865.64s**. Evidencia privada conservada en `LOCALAPPDATA/OCOTE/f11-final-gates/d9a084e0-42a0-4672-9fc0-d18f3dd46534`: migration-protections.txt/pg1.txt/stage-summary.json; etapas status0/status1, release_started=false. El driver aborto antes de drenaje/release y revoco los relevos F8/F9/F10/F11 en finally. No se aplico0010 al origen ni se reinicio API/UI por ese intento; no convertir el ensayo UUID aprobado en migracion real ni reutilizar su sello.

El titular autoriza solo correcciones y comprobaciones locales antes de nueva captura, sin powershell.exe/base real/servicios. Cambios previos de tests: iat/exp/auth_time OIDC ahora se calculan al ejecutar, no al recoger una suite larga; recurrencia usa worker F11 para fixtures0010 y test de roles reconoce0009/0010 sin debilitar verificaciones de privilegios. [Fixture API](../backend/tests/test_identity.py) ahora declara client127.0.0.1:50000: TestClient usaba host no-IP y las keys lo rechazaban correctamente, incluso sin CIDR configurado. No se relaja client_ip_allowed ni se aceptan cabeceras de IP fabricadas.

Lectura saneada del log local ya escrito identifica audit_events_event_type_check rechazando federation_started. [Revision0010 no aplicada](../backend/alembic/versions/20261126_0010_integrations.py) preserva la expresion previa completa mediante pg_get_expr/OR y agrega exclusivamente service_authenticated, federation_started/verified/failed/consumed y external_identity_provisioned/revoked/bound/authenticated. Esto corrige SSO y el siguiente bloqueo latente de keys autenticadas, sin quitar el CHECK, permitir eventos arbitrarios ni tocar0001-0009/grants. Regresion PG0 comprueba el SQL emitido; [prueba UUID](../backend/tests/test_f11_postgres.py) deja casos positivos de tipos previos/F11 y negativo de unknown_f11_event pendientes de PG1, no ejecutados ahora.

El test webhook esperaba un evento anterior a la suscripcion, excluido intencionalmente por el worker. Ahora crea una tarea despues de suscribirse, comprueba el recurso exacto entregado y pasa request.app con la misma boveda sintetica del fixture; no busca un sello real para la instancia UUID ni cambia el corte temporal/alcance/firma/replay/lease del backend. Validacion focal F11+helper: **179 aprobadas/9 omitidas/12 advertencias/5.99s**. PG0 completo con OCOTE_RUN_PG_TESTS=0: **433 aprobadas/103 omitidas/12 advertencias/15.44s**; Ruff backend, pip check y git diff --check aprobados. Advertencia LF->CRLF preexistente de styles.scss sin modificarlo en esta correccion. Angular213/213/build432.79kB/visual68-142 anteriores conservados, sin repetirlos porque no cambio UI.

Inspeccion solo de archivos confirma sellos F8-F11, maintenance.json, index.lock y perfiles ocote-f11-chrome ausentes; no lectura/descifrado/renovacion de credenciales. Retirado exclusivamente el venv compilador temporal ocote-f11-lock.xSVjFB tras verificar mediante EnumProcesses/QueryFullProcessImageNameW que no habia ejecutables en ese directorio; sin terminar procesos. Logs/backups/capturas/directorios de evidencia conservados. No nuevas conexiones SQL, bases UUID creadas/eliminadas, arranques, drenajes ni sondeos HTTP/TCP en este paso; no afirmar nuevamente cero bases UUID ni salud actual. Ultimo origen SQL comprobado0009/58 tablas/10 releases terminales,0010 sin aplicar/67 proyectadas; F11 abierta.

Preparacion local lista para **nueva entrada explicita del titular** en la tarea visible `OCOTE F11: credencial administrativa`, DPAPI F11 propio/TTL60min/sin eco y confirmacion de sellado, nunca por chat ni renovacion/reutilizacion de sellos. La nueva operacion debe revalidar origen/residuos y gates, repetir UUID/no-op/protecciones y PG1 completo; solo si ambos aprueban, drenaje Win32/release guia05-seccion7/backups-restores/preservacion y revocacion finally. No ejecutar API0010/worker contra origen0009. F8-F10 cerradas/F12 bloqueada/Setup Wizard y empaquetador in-house posteriores a F12; pruebas locales no homologan proveedor/cliente ni acreditan la semantica SQL corregida. Los estados de captura pendiente/no PG1 de secciones previas son historicos en lo sustituido por esta acta.

## 24. F12 Autorizada En Dos Cortes (2026-11-26)

### Cierre F12 Tras Release0011 (2026-11-26)

El titular confirmo **nueva credencial sellada y continuacion con huella congelada5c79247dbdf37744f87e18ec325bad2d743455c6352d61ddd3063749ac250680** para completar y cerrar F12. Se revalidaron SHA256 del manifiesto de correcciones **ebe763b3d235ad077a1a028f91d25e22d5f5321e59d307e76c38f5de68ac5d6d**, sus200 archivos incluidos todos los tests, conjunto y huella; solo sello F12 nuevo/sin mantenimiento/8445 cerrado. init-dev --check aprobo PostgreSQL18.4/127.0.0.1:5432/ocoteAppDatabase ya activo. No se cambio codigo/tests/locks durante los gates ni se renovaron sellos. **F12 queda cerrada local/sintetico, no homologada para cliente/produccion.** Esta acta sustituye todos los bloqueos/esperas/inventarios previos en lo actualizado y conserva intentos fallidos/Corte1/F1-F11. Fecha local2026-11-26, eventos de cierre2026-11-27 UTC.

| Gate                                                                      | Resultado acreditado                                                                                          |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| Correcciones locales previas sin cambios durante Corte2                   | 70 F12 focales; PG0646 aprobadas/107 omitidas/12 advertencias, Ruff backend/pip check aprobados               |
| UUID completo0010->0011/no-op/preservacion/protecciones/imports/auditoria | 4 aprobadas/4 advertencias/26.74s;28.406s por driver                                                          |
| PG1 completo posterior al UUID                                            | 753 aprobadas/0 fallidas/12 advertencias/858.01s;861.766s por driver                                          |
| Angular21 conservado de Corte1, sin cambios UI posteriores                | 224 ChromeHeadless; produccion433.28kB/Architect success=true con typecheck/budgets intactos                  |
| Visual sintetico conservado de Corte1                                     | 34 capturas1280/360 CSS,78 peticiones interceptadas,374 muestras de contraste activo/sin errores; no E2E real |
| Release controlada posterior a ambos gates                                | 0617294b-4ae0-4c81-b6a6-d13949467736 complete/succeeded/version2/F12_LOCAL_VERIFIED                           |

**Release real:** evidencia privada nueva **LOCALAPPDATA/OCOTE/f12-final-gates/0197469f-1545-4f99-9f8a-de83547d4c35/f12-0617294b-4ae0-4c81-b6a6-d13949467736**, requestf86eecf0-6442-4b01-898a-b5d8ffc4025c. API8000 ya estaba ausente al preflight/drenaje nativo verificado; no se detuvo un PID ajeno. Protocolo guia05-seccion7 con lock/mantenimiento sin escritores: dump before/restore UUID real/comparacion de catalogo y seguridad/upgrade aislado0011/no-op/grants/boveda; despues upgrade de origen/no-op/preservacion de67 tablas/cinco nuevas vacias, registro de release y dump recorded/restore real; revalidaciones TTL/quietud/artefacto/raiz/catalogo/ACL antes de CAS propio; CAS succeeded/complete/v2 y dump terminal/restore real/preservacion/grants/boveda finales. Solo se admitieron las equivalencias de casts constantes de dos indices/dos triggers ya autorizadas en F11, sin ampliar comparador ni relajar guardas/funciones/propietarios/ACL. **f12_succeeded a2026-11-27T05:13:18.528502Z**; mantenimiento retirado unicamente por driver al aprobar todo, F8-F12 revocados/ausentes en finally de hijo y wrapper. stage-summary confirma estados0/0/0 y release_started=true.

| Dump restaurado realmente | Bytes  | SHA256                                                           |
| ------------------------- | ------ | ---------------------------------------------------------------- |
| before.dump               | 532342 | b40577eb26b44e41e2d1f15d58ddd45a7e6c38dcea43451be8ea5ee77d00e4ce |
| recorded.dump             | 583049 | 76f707f705edc8ff016def340e9310ccc27302c3e0577fe996a25ddbdda5275f |
| terminal.dump             | 583036 | 9c40a9f5c8a63f7b1429396f8d8894b00b42e62311ed63b573e21811a3572881 |

Manifiestos before/recorded/terminal contienen hashes de dump/snapshot y verified_at reales. **artifact-manifest.json SHA25676c810133660d7870661e9b55c15db3df38440a88e7845dbcaec274757733af8** corresponde al conjunto de artefacto del release; no confundirlo con la aprobacion de200 archivos/huella5c79247d, que incluye ademas tests/config/locks. events.jsonl SHA256**024203f03ab2840010bd8daaecad6b333ed9a9e01d8fdf1a2f3305837ed750c1**. Ningun manifiesto/dump/evento anterior sobrescrito; directorios c8f6479b/d7251be4 y F11 conservados.

**Verificacion independiente posterior:** closure-database.json, conexion exacta **ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK** con default_transaction_read_only=on. Head20261126_0011/**72 tablas/12 releases terminales (11 succeeded/1 failed historico)**; propia0617294b complete/succeeded/version2/F12_LOCAL_VERIFIED, cero running/UUID/constraints sin validar. import_jobs/import_rows/export_jobs/retention_policies/backup_records vacias;67 tablas/historia/originales/finales anteriores preservados por gates/restores. Instancia331b3cce-401c-468e-b1c8-3b0ede344fc8 y raiz DPAPI coincidente con F11/SHA25608dd2b0cfd5fa274ed2c953e81bc8da157c92680201019d80462fd56940bd8c4. Los200 archivos mantienen huella congelada5c79247d; protegidos y55 pins/hashes previos intactos. Cero sellos F8-F12 y mantenimiento. No nuevas operaciones administrativas para este diagnostico/cierre.

**Reapertura real:** API0011 **PID18636/127.0.0.1:8000** iniciada con env -u PGPASSWORD y sin OCOTE_RUN_PG_TESTS. live200/ready con token solo en memoria200/ready sin token403. HTTPS8443 respondia pero su main aun era F11: se sustituyo exclusivamente ng serve **PID29768** tras handle Win32/imagen node.exe/cwd del checkout/argv de CLI normalizado por CommandLineToArgvW/listener revalidado; la API18636 no se afecto. Angular21/F12 **PID24780/https://localhost:8443** recompilo y sirve main.js, rutas importaciones/reportes-ejecutivos/administracion/operaciones y sus tres entradas lazy200; proxy live200/ready autenticado200/sin token403. **8445 cerrado**. Misma configuracion SSL/AUTH_ORIGIN/Secure/proxy y mismo certificado/leaf SHA256**d05ed92909ca2a4f9a3d93243837a51994f020ed2db4e3bbef781024d1f9e747**, cliente TLS CERT_REQUIRED/check_hostname=true/CA local explicita, sin bypass ni cambio de confianza global. service-verification.json registra la comprobacion inicial anterior al reemplazo de UI; **ui-before-restart.json** registra propiedad/PID/certificado, y **ui-bundle-verification.json SHA2567c9a125138cc07094db7e407c62c208a53b13df9d45869f0f6a9cfe5ae5d2cd3** acredita las rutas/entradas lazy y salud finales. No se extrajeron tokens de sesion ni se llamaron endpoints de negocio para esta comprobacion. La confianza del certificado autofirmado sigue pendiente en navegador integrado; no se acredita E2E navegable por ese cliente.

**Limites y siguiente paso:** F8-F12 cerradas local/sintetico, no cierre total del proyecto ni homologacion cliente/SSO/proveedores/AV/almacenamiento/agente/custodia/recuperacion off-host/PG gestionado. Flags imports/executive_reports/advanced_operations siguen fail-closed, sin seeds ni activacion automatica; agente operativo separado no instalado/iniciado, cargas cerradas mientras falten requisitos reales. Retencion no purga historia. **0001-0011 son inmutables: no repetir apply0011/final-gates/UUID/admin, renovar/reutilizar sellos o adaptar helpers historicos sin nueva autorizacion y captura visible propia.** Wizard/empaquetador in-house siguen diferidos a trabajo final separado post-F12 con nueva autorizacion; no iniciados por este cierre. Nueve documentos rectores actualizados; validacion focal de enlaces/anclas/fences/JSON/JSONC/diff, sin repetir negocio ni reconectar BD por los cambios documentales.

### Autorizacion Y Criterios Originales F12 (2026-11-26)

El titular autoriza F12 RF-34/RF-35/RN-19/RN-20 y confirma excepcion minima Python para dependencias XLSX/PDF con hashes y sin actualizar pins previos. **Corte1 implementado/validado localmente segun resultado siguiente, sin migracion ni cierre F12.** Origen conocido20261126_0010/67 tablas/11 releases terminales; F8-F11 cerradas y evidencia intacta. Propuesta0011 solo hacia adelante; no aplicada ni inventario instalado nuevo. Setup Wizard/empaquetador in-house siguen diferidos al cierre final post-F12.

**Limite Corte1:** contratos, implementacion backend/Angular21/modelos/revision0011/herramientas F12/tarea administrativa preparada pero no lanzada; PG0 completo con OCOTE_RUN_PG_TESTS=0, Ruff/pip, Angular completa ChromeHeadless/build/visual aislado1280-360 CSS,8445 cerrado al terminar, nueve documentos y git diff --check. No PG1/UUID/administracion/captura/aplicar0011/reinicios8000-8443 ni powershell.exe. No usar runtime como admin ni worker/artefacto0011 contra origen0010. Corte2 requiere gates locales completos y nueva captura/confirmacion explicita propia F12 para UUID/PG1/release.

RN-19: parser mantenido/AV fail-closed; CSV UTF-8 o XLSX sin macros/formulas/enlaces externos. Techo1000 filas/100 columnas/10MiB comprimidos/64MiB expandidos/100000 celdas/ratioZIP<=100 y limites security_policies menores o iguales. Dry-run solo job/staging cifrado/expirable, sin dominio; mapeo allowlist y huella de archivo/mapeo/config/catalogos/permisos. Commit explicito/expected_version/idempotency_key/preview_hash, locks canonicos/revalidacion y atomicidad total/auditoria-outbox;409 invalida preview, no aplicar filas buenas en silencio ni modificar originales/finales/roles/historia.

Reportes A/G/L dentro de alcance servidor; C403. Evaluaciones solo finales desde snapshot original/calculation_version/zona/corte, sin recalcular ni ranking. Limites export_max_rows+1/security_policies.export_max_bytes/16MiB, sin truncar; texto XLSX seguro como texto y CSV neutralizado, PDF sin recursos remotos/JS/HTML arbitrario. Descarga reautoriza alcance/auditoria fail-closed; no exponer storage/secretos/rutas.

RN-20: consola solo admin, reautenticacion para backup/update, runtime sin shell/pg_restore/Alembic ni credenciales migrador. Agente de operaciones separado con protocolo autenticado/capacidades y destinos aprobados, sin shell remoto ni restore sobre origen; agente ausente falla cerrado. Retencion versionada categoria/dias/legal_hold/responsable/aprobacion, nunca borra historia/evidencia/originales/finales/releases por reducir dias. Sin purga historica ni homologacion proveedor/SLA.

Preparacion de modelo: import_jobs/import_rows/export_jobs/retention_policies/backup_records en0011, enlazados a job_runs/usuarios/instancia/boveda segun arquitectura; inventario proyectado72 tablas sujeto a migracion/modelos/gates, **no instalado**. Nuevos event_type de audit_events y codigos de modulo/job solo mediante0011 conservando vocabularios previos. Flags imports/executive_reports/advanced_operations fail-closed/sin seeds, activacion explicita en Modulos posterior a release. API /api/v1/imports (crear/consultar/dry-run/commit), /executive-reports (crear/consultar/descargar) y /admin/operations (salud/backups/retention-policies); contratos tipados/permiso por rol y departamento/expected_version409/problem+json saneado. Rutas finales y criterios se concretan antes del codigo correspondiente.

**Dependencias:** preflight sin SQL comprobo solo lxml6.1.3/Pillow13.0.0, sin parser XLSX ni render PDF dedicado. El titular aprobo excepcion acotada pyproject.toml/requirements.lock. Versiones revisadas PyPI/OSV: openpyxl3.1.5 MIT, ReportLab5.1.2 BSD (compatible con Pillow13 existente), defusedxml0.7.1 PSFL, et-xmlfile2.0.0 MIT, charset-normalizer3.5.3 MIT; sin avisos en esta consulta, no garantia de ausencia de vulnerabilidades ni homologacion. Declaraciones directas anadidas; dry-run de las tres directas aprobado. Hashes/instalacion/imports/gates aun pendientes; resto de pins/locks/archivos protegidos intactos. No se declaran features implementadas por estas declaraciones.

El trabajo inicial de dependencias/contratos/implementacion/gates queda actualizado por el resultado siguiente. Ninguna tarea de captura F12 ni sello creados en Corte1. Los cierres F11 inferiores conservan su evidencia historica; no son permiso para administrar de nuevo.

### F12 Corte2 Bloqueado En JSONB Y Correccion Integral Local (2026-11-26)

El titular confirmo otra **captura F12 nueva** y autorizo completar Corte2, con revision preventiva/correccion amplia dentro de F12 antes de consumo, sin PowerShell/secretos/relajar seguridad o tocar protegidos0001-0010. Si un gate real fallaba, autorizo recopilar todos los fallos observables y dejar correcciones locales completas para una captura adicional. Se ejecuto esa secuencia; **F12 sigue abierta,0011 no aplicada en origen, PG1/drenaje/release no iniciados**. Esta acta sustituye la correccion previa de solo fixture en lo actualizado; conserva todos los intentos/Corte1/contingencia PID. Wizard/empaquetador in-house post-F12.

**Revision preventiva anterior al consumo:** fixture PUT/versiones actuales confirmado; auditoria0011 conserva vocabularios y cuatro equivalencias acotadas/DDL saneado/catalogos en f12_release. Se encontraron dos desajustes heredados en tests: el ensayo F9 sobre head actual importaba tools.f11_worker (rechaza0011) y test_postgres no incluia0011 en la lista de revisiones publicadas del chequeo de roles. Se corrigieron a tools.f12_worker y0011, manteniendo todas las guardas/privilegios y tests de helpers historicos sin modificarlos. PG0640/107 omitidas/12 advertencias/13.86s, Ruff/pip aprobados antes de consumo; codigo productivo aun coincidia con huella760c5e de Corte1. Evidencia privada **LOCALAPPDATA/OCOTE/f12-preventive/a06b7644-df30-4ed8-a769-1f629a4d2e57/before-capture.json**, SHA256**fb150c355277d95db5cf0b5bf1919a16fd0114af2f9d98db50cfc39c6ca8efa3** con hashes de tests y contexto. init-dev --check aprobo PostgreSQL18.4/127.0.0.1:5432/ocoteAppDatabase ya activo.

**Corrida real fallida:** directorio nuevo **LOCALAPPDATA/OCOTE/f12-final-gates/d7251be4-166c-4bea-a408-28d533c45fb9**. migration-protections completo **2 aprobadas/2 fallidas/4 advertencias/26.09s** (27.593s por driver). Aprobados realmente: UUID0010->0011/segunda corrida no-op/preservacion67 tablas/cinco nuevas vacias/72 tablas/grants, y vocabulario audit_events con rechazo a evento desconocido/guardas append-only. Fallaron ambos flujos de importacion al crear POST /api/v1/imports:409 DEPENDENCY_OR_DUPLICATE_CONFLICT, antes de dry-run/commit. No se ocultaron mas fallos de esa corrida ni se ejecuto PG1 fuera del orden de gates. El driver devolvio1/detuvo/revoco F8-F12 en finally, release_started=false; API23412 no drenada.

migration-protections.txt:3356 bytes/SHA256**9aa9b8492ba255b082a311614cff189ba9213701a44d572bdf9eb0fd9b44f43b**; stage-summary.json:121 bytes/SHA256**b4a52f95d36e8b780df77f66164cdbb50fc80c10e8a6a1efb09f080bdfe61ad6**. No pg1.txt/release.txt, ledger F12 o dumps before/recorded/terminal porque esas etapas no se alcanzaron. post-failure.json/SHA256**d3516497acbf653ba878e57ed69996c219ea0c699012cad6dbc1843758404fc0** confirma mediante ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK **origen0010/67 tablas/11 terminales (10 succeeded/1 failed historico), cero UUID/tablas F12, raiz DPAPI coincidente con F11**, sin mantenimiento/cero sellos/API23412 sin reinicio/8443 abierto/8445 cerrado. Evidencias previas intactas; ninguna reapertura artificial ni cambio manual del ledger.

**Causa comun demostrada:** solo se extrajeron nombres sanitizados de constraints del log, sin SQL/parametros/valores: **ck_f12_operation_payload**. El bind_processor PostgreSQL de JobRun.operation_payload y ImportJob.result_ids estaba en none_as_null=False, por lo que Python None emitia **JSON `null`**, no SQL `NULL`.0011 exige SQL NULL para operation_payload de import/export/recurrence, y arrays validos para result_ids cuando corresponde. No es un fallo cosmetico del comparador ni justifica relajar el CHECK. Se corrigieron ambos modelos a **JSONB(none_as_null=True)**; JSON.NULL explicito conserva su significado y no se promueve a NULL SQL.

**Prueba adicional real, no administrativa:** SELECT de constantes con bindings SQLAlchemy/psycopg sobre conexion runtime default_transaction_read_only=on/ROLLBACK, sin DDL/DML/tablas temporales o UUID. Para ambas columnas Python None produce IS NULL=true; JSON.NULL produce IS NULL=false/jsonb_typeof='null'. La expresion exacta del CHECK acepta import/export/recurrence con SQL NULL y backup con objeto permitido, y rechaza import con JSON null. **jsonb-readonly-proof.json/SHA2569f9d5bafc214cb8cb7f962dc066fbbce5239c57acc37027d8abd53b2becf1da1** en la carpeta fallida. Esto acredita la causa/binding/expresion virtual, no que la creacion/preview/commit completos ya hayan pasado tras corregirlos.

**Lote integral de correcciones locales posterior al fallo:** ademas del binding, ImportJob visible para lider ahora exige departamento capturado igual al actual, incluyendo rechazo de staging global creado antes con rol admin; no solo otro departamento no nulo. Sin relajar ningun permiso. El fixture F12 captura SQLSTATE/constraint/tabla/columna y solo codigo guard F\*\_... de errores SQL, los adjunta a asserts de creacion/preview/commit y retira el listener al cerrar. Nunca registra SQL, parametros, ciphertext ni message_primary arbitrario. Se revisaron todos los JSONB opcionales F12 (solo los dos anteriores), el resto del flujo de imports y el caso de recurrencia actualizado; no otro bloqueo local evidente confirmado, no una garantia de ausencia de futuras diferencias reales.

**Gates locales del lote final:**70 F12 focales aprobadas; **PG0 completo646 aprobadas/107 omitidas/12 advertencias/13.13s**, Ruff backend y pip check aprobados/editor sin errores. Positivos y negativos de SQL NULL vs JSON null, staging global/otro departamento y diagnosticos sin secretos. No nuevos ensayos UUID/PG1 ni reuso de captura revocada. Sin cambios UI/dependencias/locks/0011/herramientas/comparador respecto a Corte1, por lo que Angular224/build433.28kB/visual34-78-374 se conservan como evidencia anterior de UI no modificada, no se reejecutan para simular cobertura PostgreSQL.

**Nuevo manifiesto de correcciones:** **LOCALAPPDATA/OCOTE/f12-local-corrections/1d212121-bf6a-4fae-9e14-79bfafa3d024/manifest.json**, SHA256**ebe763b3d235ad077a1a028f91d25e22d5f5321e59d307e76c38f5de68ac5d6d**. Nueva huella **5c79247dbdf37744f87e18ec325bad2d743455c6352d61ddd3063749ac250680** calculada sobre JSON canonico files de **200 archivos**, produccion/src/logos/herramientas/migraciones, pyproject/requirements.lock/package-lock/tareas/angular.json y **todos los Python de backend/tests**. Ya no se excluyen tests de esta aprobacion. Manifiesto original Corte1 y huella760c5e se conservan historicos, **no describen los bytes productivos actuales**. Revalidar hash del manifiesto nuevo, cada archivo, conjunto y huella antes de consumir la siguiente captura; no regenerar aprobacion si cambian bytes sin decision/validacion.

Delta productivo exacto frente a Corte1: backend/app/models/collaboration.py (JSONB SQL NULL, SHA2564fd30d0a59351e384f4f67ea3dd8c9f25401c2dd90c425faf165bcc9e78dc4f0), backend/app/models/bulk.py (result_ids SQL NULL, SHA256ac718d800f332fa4ce5665eb115c00724bda4e0c5283c053767ed4eb1bff8b01), backend/app/services/bulk.py (alcance lider, SHA2569e5f8c30b211d5194104a2f2dc3e3a52ffb94d3b3cde76c7f4cedfbc9dafcfb1). Tests modificados: test_f9/test_postgres preventivos, test_f12_postgres diagnostico y test_f12 negativos. Ningun otro archivo productivo o protegido cambio en este lote; scripts/logos/package-lock/migraciones0001-0010/helpers historicos y55 pins/hashes anteriores intactos verificados offline.0011 permanece byte a byte como Corte1, aun no aplicada en origen.

**Estado final y siguiente paso:** API23412 y8443 sin reinicios/drenaje,8445 cerrado/cero builds/mantenimiento/sellos F8-F12, cero UUID posteriores al fallo confirmado y ningun UUID adicional creado. F8-F11 cerradas/F12 abierta/origen0010/67/11 terminales preservado. Titular debe ejecutar otra captura visible propia F12 y confirmar continuacion con **huella5c79247d...**, nunca secreto por chat ni renovacion/reutilizacion silenciosa. Directorio nuevo, no d7251be4 ni c8f6479b; repetir etapa completa UUID/protecciones con codigo/tests corregidos, despues PG1 completo y solo con ambos verdes drenaje/release0011 seccion7/restores/ACL/grants/boveda/CAS y revocacion finally. Si aparece otro fallo real, conservar toda evidencia/maintenance cuando proceda y diagnosticar todos los fallos observables, sin falsear cierre. **Wizard/empaquetador in-house diferidos al cierre final post-F12.**

### F12 Corte2 Bloqueado En Fixture Y Corregido Localmente (2026-11-26)

El titular confirmo **nueva captura F12 sellada** despues de recuperar PostgreSQL/PID19700 y autorizo reanudar Corte2 con huella **760c5e0007b61644ea77fa7778f92e99c6feabaa09711415f27e792d1dce3791**. Se ejecuto el driver autorizado en directorio privado nuevo; **gate UUID/protecciones bloqueado, PG1/drenaje/release0011 no iniciados y F12 no cerrada**. Esta acta sustituye la espera anterior en lo actualizado; conserva contingencia PID, Corte1 y F8-F11 cerradas. Wizard/empaquetador in-house siguen diferidos al cierre post-F12.

Preflight offline aprobo manifiesto Corte1/hash/archivos/huella exactos, solo sello F12 nuevo y ningun mantenimiento; API23412/127.0.0.1:8000 verificada/8443 abierto/8445 cerrado. init-dev --check aprobo PostgreSQL18.4/127.0.0.1:5432/ocoteAppDatabase ya activo sin cambios de datos. Se ejecuto tools.f12_local final-gates, sin modificar artefacto/tests durante el ensayo. Nueva evidencia privada **LOCALAPPDATA/OCOTE/f12-final-gates/c8f6479b-a146-499c-9e43-f29cbab519f6**; el directorio fallido no se reutiliza.

**Resultado real de migration-protections:** **1 aprobada/3 errores de setup/4 advertencias/26.11s** (28.203s medidos por driver). test_real_f12_additive_migration_noop_preservation_and_privileges **aprobo realmente en UUID**0010->0011/segunda corrida no-op/preservacion de67 tablas y campos historicos/cinco nuevas vacias/72 tablas/grants F12. No demuestra el flujo funcional posterior. Los tres tests dry-run/commit-idempotencia, conflicto y vocabulario/guardas no llegaron a su cuerpo: f12_api envio **POST /api/v1/admin/security-policy y recibio405 Method Not Allowed**. Se trata de un defecto del fixture F12 entregado en Corte1, no de permiso para ampliar metodos o relajar servidor. No declarar el gate UUID/protecciones completo aprobado porque paso un solo caso.

El driver devolvio1, detuvo la secuencia antes de PG1/drenaje/release y revoco F8/F9/F10/F11/F12 en finally. stage-summary.json:121 bytes/SHA256**a0ba43f1b4b20b2672b48215710138624c4d90b2b378b76cb78bbd04ef786220**, release_started=false y unica etapa migration-protections/status1. migration-protections.txt:3903 bytes/SHA256**83d0012c7a76836c1c322e08ec158b38e452642e9e17ee876700f9dea2c34079**. No pg1.txt/release.txt, manifiesto de release F12 ni dumps before/recorded/terminal F12 porque esas etapas no se alcanzaron. Evidencia original intacta; no se renovo/reutilizo captura tras fallo.

**Verificacion independiente posterior** ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK confirma base exacta/**head0010/67 tablas/11 releases terminales (10 succeeded/1 failed historico)**, **cero UUID/cero tablas F12 instaladas**, raiz DPAPI coincidente con la original F11. API23412 sigue escuchando/no drenada,8443 abierto/sin reinicio,8445 cerrado; sin mantenimiento y **cero sellos F8-F12**. No nueva release o ledger F12 ni cambios manuales de datos. post-failure.json/SHA256**dea4f497da365a76b7501be84296803e3c85d58a704b3b5b48d99bcdce4bcdb8** en la misma carpeta preserva estado y hashes de la evidencia fallida. No nueva salud HTTP ni API0011 lanzada.

**Correccion local despues del fallo, sin reintento administrativo:** solo backend/tests/test_f12_postgres.py y test_f12.py. Se extrajo configure_f12: GET /api/v1/admin/configuration obtiene version actual de security_policy y cada modulo; **PUT** en /admin/security-policy y /admin/feature-flags con expected_version real. No se suponen politica/flags inexistentes ni se inventan versiones. Nueva prueba PG0 invoca el helper con cliente local y contrasta cada PUT con el router real, verificando seis llamadas/versiones; no usa SQL ni secreto operativo. No se modifican routers, autenticacion, roles, scopes, auditoria, locks, validaciones o0011 para arreglar la prueba. No se vuelve a crear UUID ni consumir autorizacion revocada.

**Gates locales de correccion:**64 F12 focales aprobadas; **PG0 completo640 aprobadas/107 omitidas/12 advertencias/13.95s**, Ruff backend y pip check aprobados/editor sin errores. El unico ajuste posterior a PG0 fue orden de imports del test nuevo por I001; Ruff reejecutado aprobado. No se repiten Angular/build/visual sin cambios productivos/UI. Evidencia Corte1 original639/107/Angular224/build433.28kB/visual34-78-374 se conserva historica, no se reescribe con los resultados nuevos.

**Huella productiva sigue760c5e0007b61644ea77fa7778f92e99c6feabaa09711415f27e792d1dce3791**, y todos los archivos del manifiesto Corte1 coinciden. Ese manifiesto no incluye tests: no afirmar que su igualdad valida tambien los tests corregidos. Hashes actuales independientes: test_f12_postgres.py=**7dd3996eb9b217ebebaa956412567497c53730b3dcafc243cb2658b4014dc7ef**; test_f12.py=**023b77c898b71862a615add04f4b5e9c6a1faa964068d7bb47fb7e6430ed3c91**. local-fixture-fix.json/SHA256**32a4aede6cba419c3d1dbfcccd8e8b69cefffc0ed215872476dfea5dea8fd158** en la carpeta fallida contiene alcance, hashes, gates y preflight final sin SQL. Revalidar huella y ambos hashes de tests antes del siguiente intento; cambios posteriores requieren nueva decision/validacion, no aprobacion regenerada silenciosamente.

**Estado final:** F12 abierta/0011 no aplicada en origen/72 solo proyectadas; el caso de migracion aislada aprobo, pero los flujos funcionales del fixture corregido y PG1 completo aun requieren PostgreSQL autorizado real. No prometer que PG0 demuestra su exito. Cero sellos/mantenimiento/UUID/API sin drenaje/reinicio; huella productiva/raiz/F8-F11 preservadas. No se repite excepcion PID27420 consumida.

**Siguiente paso:** titular ejecuta otra vez OCOTE F12: credencial administrativa y confirma nuevo sellado/continuacion Corte2, entrada directa sin eco/nunca por chat. Usar directorio nuevo, nunca c8f6479b; revalidar contexto/huella/tests/TTL/PG y repetir **toda** la etapa UUID/protecciones corregida, despues PG1 completo y solo con ambos verdes drenaje/release seccion7/restores/grants/boveda/CAS y revocacion finally. Si falla, detener/preservar/revocar sin renovar silenciosamente. API0011/salud/cierre documental solo tras release aprobada; **Wizard/empaquetador post-F12**.

### F12 Preflight De Corte2 Y Recuperacion Puntual PID27420 (2026-11-26)

El titular confirmo captura F12 sellada y **autorizo Corte2 UUID0010->0011/no-op/preservacion, PG1 completo y release solo con ambos gates verdes**, seguido de API/salud/cierre si exito. Se inicio preflight seguro; **UUID/PG1/release0011 no llegaron a ejecutarse y F12 no esta cerrada**. La contingencia de disponibilidad siguiente fue autorizada de forma puntual por el titular. Corte1/codigo/huella aprobados siguen intactos; nueva captura visible propia F12 y confirmacion necesarias antes de reanudar los gates. F8-F11 cerradas/Setup Wizard-empaquetador in-house diferidos al cierre post-F12.

Preflight offline aprobo huella **760c5e0007b61644ea77fa7778f92e99c6feabaa09711415f27e792d1dce3791**, manifiesto c9e0cf75372f8da9541bb09ed7d34ede6135b263c39cd0f439358e50675341f4 y todos sus archivos, solo sello F12 nuevo y ningun mantenimiento; API23412/127.0.0.1:8000 verificada/8443 abierto/8445 cerrado. Un primer pegado de shell fallo antes de ejecutar Python y se repitio solo el preflight offline, sin captura consumida ni SQL por ese fallo. init-dev --check detecto cluster detenido; arranque seguro init-dev rechazo postmaster.pid inesperado. No se sorteo el helper ni se llego al driver final-gates. **Relevos F8-F12 revocados inmediatamente** antes de contingencia; no se reutiliza esa captura aunque no se hubiera descifrado para un ensayo.

Diagnostico inicial exclusivamente de lectura Win32/TCP/archivo y metadatos de log: postmaster.pid con **PID27420/SHA256591accd54c2397acdcc643a3921cc6759167c3cfa4a8f2125840ba7b935fae4c**, OpenProcess sin handle/WinError87 y ninguna entrada TCP5432 IPv4/IPv6; hash del archivo intacto. API23412 y HTTPS29768 seguian escuchando,8445 cerrado/sin mantenimiento/cero sellos. El log no permitio determinar causa exacta de parada y no se publicaron SQL/filas/secretos de logs. Evidencia privada **LOCALAPPDATA/OCOTE/f12-preflight/1525c152-0567-41bd-8e6e-a3ba0f307153/preflight.json**, SHA256277741d201ee31dd5aa46a0de9c67316610fe26f632fffb5a469934ec054b37d. No afirmar caida causal por el simple archivo huerfano.

**Autorizacion puntual del titular consumida:** respaldar con ACL privada/hash, revalidar dos veces proceso inexistente/5432 libre/identidad y hash del archivo, retirar exclusivamente ese postmaster.pid y usar arranque/check seguros. Se ejecuto sin PowerShell, reset/initdb/restore, borrar data, matar procesos o tocar otro PID. Backup verificado por hash y private_root/ACL; dos OpenProcess WinError87 y tablas TCP sin entrada5432, st_dev/st_ino/tamano/mtime_ns/hash iguales hasta la retirada. Archivo original retirado solo despues de guardar evidencia previa; no permiso general para retirar otro archivo ni repetir esta excepcion.

Evidencia de recuperacion: **LOCALAPPDATA/OCOTE/runtime-diagnostics/b4be7bee-db19-41fb-8b42-19646bf44188**; postmaster-27420.pid.backup conserva SHA256591accd54c2397acdcc643a3921cc6759167c3cfa4a8f2125840ba7b935fae4c, before-removal.json y removal-result.json/SHA256db2cbc85c07e6891637a99364de8238fa356a1d7e63cb5e48e096aab12c2a97e conservan aprobacion y doble comprobacion. Copia privada fuera del checkout, no evidencia F11/Corte1 sobreescrita. Sin otros procesos detenidos ni datos/configuracion alterados manualmente.

**Arranque y comprobacion reales:** init-dev arranco el cluster existente, detecto ocoteAppDatabase ya presente y confirmo PostgreSQL18.4/127.0.0.1:5432; init-dev --check posterior aprobado. Sin migraciones, seeds, paquetes o inicializacion de cluster nuevo. **Postmaster actualPID19700**. Consulta independiente **ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK** confirma base exacta/head20261126_0010/**67 tablas/11 releases terminales (10 succeeded/1 failed historico)**; F11 release2fa9dc8d-7028-4f24-8000-f468897b0bb4 complete/succeeded/version2/F11_LOCAL_VERIFIED, **cero UUID/cero constraints sin validar/cero tablas F12 instaladas**. Raiz DPAPI coincide con la original F11; manifiesto/huella de Corte1 revalidados sin diferencias. post-start.json/SHA2560532492f51cddd901e07cbbedb6f322cb96d94277dee3a246cdeb6700c7c8231 en la misma carpeta privada.

**Estado final de esta contingencia:** PostgreSQL disponible, API23412 y HTTPS29768/8443 no drenadas/reiniciadas,8445 cerrado/sin mantenimiento/**cero sellos F8-F12**; no nueva validacion HTTP ni API0011 lanzada, no cierre F12. No ensayos UUID, PG1, backup/restore de release, aplicacion0011, ledger F12 o CAS ejecutados. Los gates de Corte1 siguientes conservan su validez local/sintetica, no sustituyen esos gates PostgreSQL pendientes. Datos y67 tablas se preservan; el estado SQL aqui si es medicion posterior al arranque, no una inferencia de Corte1.

**Siguiente paso:** el titular debe volver a ejecutar OCOTE F12: credencial administrativa y confirmar nuevo sellado/continuacion de la autorizacion Corte2. No lanzar tarea ni renovar captura en su nombre, nunca secreto por chat ni reutilizar relevo revocado. Tras confirmacion, revalidar huella/evidencia/contexto/TTL/PG y usar directorio privado nuevo para final-gates UUID/PG1/release condicional. Si falla cualquier gate, detener/preservar evidencia/revocar en finally; no crear falsos cierres ni ampliar reglas durante el intento. **F12 abierta/0011 no aplicada/72 solo proyectadas/Wizard-empaquetador post-F12.**

### F12 Corte1 Implementado Y Validado Localmente (2026-11-26)

**Corte1 tecnico completado local/sintetico y listo para nueva captura/confirmacion de Corte2; F12 no migrada ni cerrada.** No PostgreSQL administrativo, PG1, UUID, init-dev, SQL de origen, captura administrativa ni reinicio8000/8443 en este corte; tampoco powershell.exe. Inventario conocido de cierre F11 sigue0010/67 tablas/11 terminales, no una nueva medicion SQL.0011 desde0010 propuesta en codigo, cinco tablas/72 proyectadas, ninguna aplicada ni sembrada en origen. Flags imports/executive_reports/advanced_operations instalados en contrato/codigo, ausentes o apagados fallan cerrado hasta activacion explicita en Modulos despues de release. API activa sigue proceso F11 en memoria, no API0011 contra0010.

**Backend entregado en codigo:** modelos/DTO/router bulk y servicios bulk/executive_reports/advanced_operations; core tabular y operations_agent. CSV UTF-8/XLSX con openpyxl/defusedxml, ZIP/celdas/filas/columnas/ratio/XML acotados, sin formulas/macros/enlaces externos/objetos activos. Antivirus fresco fail-closed reutilizado, con inyeccion sintetica solo en tests. Maximo5 stagings activos por actor y rate-limit existente10/min cuenta/50/min cliente. Mapeo allowlist/DTO de alta/metadata F9, preview sin INSERT de dominio, errores saneados y solo titulo/fechas/horizonte normalizados visibles al autorizado. Staging y filas cifrados/expiran; commit expected_version/preview_hash/idempotency_key revalida configuracion/permisos/referencias bajo locks y llama altas existentes en una unidad de trabajo. Historial filtra entidad/departamento antes de paginar; cambio de rol/departamento limpia UI. No upsert, truncado ni commits parciales.

Reportes PDF/XLSX solo desde Evaluation final/EvaluationItem.snapshot_data, summary/metrics/calculation_version/zona/corte originales; sin recalculo/ranking. Texto XLSX explicito/quotePrefix/neutralizacion; PDF escapado/sin recursos remotos ni JS, fuente embebida de ReportLab; glifo no soportado422 en vez de sustitucion silenciosa. Resultado cifrado/temporal, descarga reautoriza alcance/vigencia/limites y audita antes del transporte; no rutas ni ciphertext por GET. Limite minimo(export_max_bytes de politica,16MiB)/export_max_rows+1 sin truncar. REPEATABLE READ agregado a rutas de reportes ejecutivos.

**Persistencia0011:** import_jobs/import_rows/export_jobs/retention_policies/backup_records; FK RESTRICT, indices/version/estados/terminales/append-only y auditoria diferida obligatoria. Extiende event_type de audit_events conservando expresion previa, flags/propositos de claves/kinds de jobs sin borrar vocabularios. job_runs admite identidad tecnica nula solo en clases humanas import/export; recurrencia/operaciones conservan requisitos de principal/revision. operation_payload JSONB solo para comandos backup/restore_verify y no mutable. Payload cifrado con AAD formato2 por instancia/owner/version y proposito, techo16MiB; el cifrado de secretos conserva64KiB/formato1. Tablas nuevas vacias por diseno, sin defaults de negocio. Semantica SQL aun no ejecutada: cuatro ensayos PostgreSQL F12 preparados/recogidos/omitidos en PG0 para migracion/no-op/preservacion/grants, dry-run/commit/idempotencia, conflicto y vocabulario/guardas.

**Operacion:** consola solo admin y modulo avanzado; reautenticacion para registrar/probar/activar/desactivar agente, backups/verificaciones y retencion. Catalogo minimo de actores activos propio de operaciones, sin dependencia accidental de recurrence ni creacion automatica de actores. Agente via pipe local derivado de instancia, JSON/HMAC/nonce/plazo/tamano acotados, no pickle/URL/shell remoto. Probar no activa; activacion exige misma revision probada en10min. Runtime solo consulta/enfila jobs, nunca pg_dump/restore/Alembic ni credencial migrador. Agente ausente/capacidad no aprobada falla503, no fabrica respaldo exitoso. Politicas versionadas de categoria/dias/legal_hold/responsable/aprobacion no purgan historia, evidencias, originales, finales ni releases; no se implementa purga automatica o DELETE de historia.

Ejecutor tools.f12_operations preparado, **no instalado/iniciado**: configuracion DPAPI explicita de instancia/principal/destino aprobado y secreto compartido directo sin eco, nunca por chat. Solo backup/restore_verify de jobs revalidados y con captura temporal F12; backup con manifest/root/snapshot, cifrado streaming AES-256-GCM/DEK envuelta, restore UUID aislado y comparador/catalogos/grants/boveda. Rechaza destinos existentes y verifica metadatos autenticados del backup, no sobrescribe origen. Fallo conserva evidencia/mantenimiento y exige decision; DPAPI local no acredita recuperacion off-host ni custodia cliente. No agente, antivirus, storage o proveedor real homologados por codigo/mocks de Corte1.

**Herramientas propias:** f12_local (contexto DPAPI/TTL60min/no-renovacion/revocacion F8-F12), f12_release (0010->0011/no-op/67->72/tablas nuevas vacias/12 releases esperadas), f12_worker (head0011 estricto antes de recurrence/notifications/webhooks), f12_operations y f12_visual. Reutilizan primitivas historicas sin editarlas; comparador F11 conserva cuatro equivalencias acotadas/DDL saneado, firmas/catalogos/ACL/propietarios/seguridad/grants/boveda. Release valida TTL>=900s/huella/identidad/raiz/catalogo antes de CAS y despues de terminal, mantenimiento hasta aprobar todo; fallo no retira ni reintenta silenciosamente. Compatibilidad0011 anadida a servicios de notificaciones/webhooks, no a helpers inmutables. Tarea OCOTE F12: credencial administrativa visible/foco/echo:false/PGPASSWORD vacio preparada, **no lanzada**.

**Dependencias:**55 pins y todos sus hashes previos preservados, cinco adiciones unicas bajo excepcion confirmada: openpyxl3.1.5, ReportLab5.1.2, defusedxml0.7.1, et-xmlfile2.0.0, charset-normalizer3.5.3. Resolver/imports/ciclo XLSX/PDF en memoria/pip check aprobados; no actualizacion automatica de Angular/package-lock. pip-tools instalado no arrancaba por pip actual: compilacion en venv temporal compatible/pip25.3, retirado tras generar/verificar lock, sin cambiar pins de aplicacion. Consulta PyPI/licencias/OSV sin avisos es evidencia de revision, no garantia de ausencia de vulnerabilidades.

**Gates finales Corte1:** PG0 completo OCOTE_RUN_PG_TESTS=0 **639 aprobadas/107 omitidas/12 advertencias/13.43s**, incluidas4 F12 PostgreSQL omitidas; Ruff backend y pip check aprobados. Angular completa **224/224 ChromeHeadless**, inicial produccion **433.28kB**, visual final **34 capturas1280/360 CSS/78 peticiones API interceptadas/cero errores**,374 muestras de contraste de texto activo sin fallos AA (3:1 texto grande/4.5:1 normal). Controles deshabilitados correctamente exentos; no acredita lector/teclado exhaustivo ni AA completa de toda la aplicacion. PNG/modelos/preview/dialogos/409/fail-closed/roles revisados, sin overflow incoherente; perfil y servidor8445 cerrados en finally. No E2E contra origen ni homologacion de proveedor/AV por este visual.

**Incidencia del runner de build, no ocultada:** npm run build y el CLI generaron bundles correctos pero quedaron abiertos al terminar. No se contabilizaron sus interrupciones como exit0. Cuatro procesos ng build propios fueron identificados por PID/comando/cwd Win32 y retirados exclusivamente; API23412 y servidor8443 no coincidieron ni se reiniciaron. Gate equivalente del mismo target ocoteApp:build:production acreditado mediante API oficial Architect con **BuilderOutput.success=true**, watch=false/typecheck/optimizacion/budgets activos y cierre de su proceso solo despues del resultado. Tarea reproducible OCOTE F12: build Architect, sin cambiar dependencias/lock Angular ni desactivar validaciones. Ultimo resultado2026-11-27T04:00:48Z; causa profunda del cleanup CLI no demostrada ni remediada mediante cambios de framework. Cero builds pendientes verificado despues. Esta salvedad de ejecucion no se presenta como un npm normal terminado limpiamente.

**Evidencia privada definitiva:** LOCALAPPDATA/OCOTE/f12-cut1/**4155ac51-6116-41c2-8c6c-6d54e07e34a3**, cut1-manifest.json/SHA256**c9e0cf75372f8da9541bb09ed7d34ede6135b263c39cd0f439358e50675341f4**; huella del artefacto codigo/locks/tareas **760c5e0007b61644ea77fa7778f92e99c6feabaa09711415f27e792d1dce3791**. visual/results.json/SHA256603c74c22d246253147c09ec1ae6636f89006bd475189bdccd62c060531272b5 y34 PNG copiados con ACL privada. La evidencia preliminar698b0657-7813-4aae-8f40-b8406fcccfbc se conserva, no es la huella final tras formato del helper. Manifiesto excluye documentos para registrar estado sin invalidar codigo; contiene hashes de fuentes/migraciones/herramientas/src/logos y pyproject/requirements.lock/package-lock/tareas/angular.json, sin .env/tokens/credenciales/datos PG.

**Contencion offline final:** cero sellos F8-F12/mantenimiento/builds pendientes;8445 cerrado; API127.0.0.1:8000 conservaPID23412 y8443 abierto sin reinicios. Git confirma scripts/public/logos/package-lock/migraciones0001-0010/helpers historicos intactos;55 pins/hashes previos intactos. No reconexion SQL para afirmar nueva medicion de tablas/releases/UUID; el origen0010/67/11 terminales sigue siendo el cierre F11 conocido. Ninguna captura F12, UUID, PG1, release0011, activacion de flags/proveedores ni escritura de origen en Corte1. No Bitbucket/sync/wizard/empaquetador adelantados.

**Siguiente paso exacto, solo del titular:** ejecutar OCOTE F12: credencial administrativa y confirmar sellado/autorizacion Corte2. Antes de consumir captura, revalidar huella de codigo contra este manifiesto, evidencia privada y contexto/puertos/mantenimiento; no regenerar aprobacion si cambia el codigo. El driver futuro corre primero ensayos UUID0010->0011/no-op/protecciones, despues PG1 completo y solo con ambos verdes drena API/release seccion7, backups/restores aislados/ACL/guardas/boveda/CAS y revocacion finally F8-F12. Captura propia visible/TTL60min/no eco, nunca por chat ni renovacion/reutilizacion. No ejecutar en este corte:

```bash
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.f12_local final-gates \
	--artifacts "$LOCALAPPDATA/OCOTE/f12-final-gates/DIRECTORIO-NUEVO-APROBADO"
```

La ruta es marcador, no un directorio ya creado ni autorizacion de ejecutar. Si cualquier gate real falla, conservar evidencia/maintenance cuando proceda y detener sin reintentos o renovaciones silenciosas. Si todos aprueban, reinicio API0011/validacion UI/salud corresponden a Corte2 autorizado, no a los resultados locales presentes. **F8-F11 cerradas/F12 abierta, Corte1 completo localmente/Corte2 pendiente; Wizard/empaquetador in-house despues del cierre final post-F12.**

### Cierre F11 Tras Recuperacion Intento04 (2026-11-26)

El titular confirmo **nueva credencial sellada** tras preparacion04 y se ejecuto el comando aprobado con huella **bf0fd41e175df976518c349555078a2a807f90b80bf3d9f9f329bd66a085a9b4**. **F11 queda cerrada local/sintetico**, no como homologacion cliente/proveedor/custodia/ClamAV. Esta acta sustituye preparacion/bloqueos anteriores en lo actualizado, conserva todos los intentos y no autoriza mas administracion. F8-F10 siguen cerradas; **F12 permanece bloqueada sin autorizacion expresa**, Setup Wizard/empaquetador in-house posteriores a F12.

Preflight offline confirmo huella exacta, seis archivos originales/mantenimiento propio intactos, solo sello F11 nuevo, directorio04 ausente y API8000 detenida. init-dev --check aprobo PostgreSQL18.4/127.0.0.1:5432/ocoteAppDatabase sin cambios ni seeds. tools.f11_local recover ejecuto04 sin driver source0009, Alembic, reaplicar0010 o powershell.exe. No se modifico ninguna herramienta/revision/manifiesto original durante la ejecucion.

**Evidencia privada definitiva:** LOCALAPPDATA/OCOTE/f11-recovery/intento-0010-04/f11-recovery-f0d48181-3adb-44d8-977d-4e384fed6d17; recovery.txt en el directorio padre. Vinculada a release **2fa9dc8d-7028-4f24-8000-f468897b0bb4** y request93731b27-42a7-4e5f-b3b7-181b6ce4c267 originales. recovery-manifest.json:17306 bytes/SHA256255dc1ae45c90f27b08f66f007f0d2993ed186c548a84505a89cb06660d9f3af; events.jsonl:2120 bytes/SHA2567619c7e8b16768a71080527705c87062f2be24104dfdfdf963220e226b5db985. Original y copias before.dump442470 bytes/SHA2566f0752086ccf2700c4d4ccdd0711240c22d84fc9cc8e87943fcea7f653b49629 y recorded.dump530346 bytes/SHA256d2d92fd8196e1d106c1849212980992b58f0addcf64e7cabed926deb6f8deee8 intactos. before/recorded/events/manifest de01/02/03 verificados por hash, sin sobrescrituras ni intentos borrados.

**Secuencia real UTC2026-11-27 (aun2026-11-26 local CST):**01:10:38.437865Z before restaurado sin upgrade;01:10:40.350845Z inicio pg_restore recorded;01:10:47.381962Z equivalencia limitada aprobada de uq_f11_provider_name_scope/uq_f8_local_kind/audit_f11_integration/guard_f11_integration;01:10:49.381166Z recorded verificado, con catalogo/ACL/grants/boveda. **01:10:51.434107Z CAS propio terminal**;01:10:54.950563Z inicio pg_restore terminal;01:11:02.336409Z equivalencia de los mismos cuatro objetos aprobada;01:11:04.523386Z terminal verificado con grants/boveda;**01:11:06.436391Z f11_recovery_verified**. No mera lectura de TOC ni simulacion: los destinos UUID se crearon/restauraron/validaron/eliminaron realmente. Cualquier otra seccion del snapshot y seguridad permanecieron estrictas; preservacion historica/conjunto de filas/catalogo/raiz/huella/TTL finales aprobados.

recorded-manifest.json:216 bytes/SHA256d276868296e554f76dd841f77a4b2a70048d0e75b26ad6d1f3086eabc3b6d272, snapshot_sha256536366ecc0f3de287f0201ba854fc141af5142eaac366274ad7a9c6d4f9b7228. **terminal.dump:530333 bytes/SHA256ad7576d7157e7e8108a5a858f8b0c9effe5c354210cba429c6549a98d90f7933**; terminal-manifest.json:233 bytes/SHA25623c09167e61358a5b7919d842b4ad76835a26d62946b8e4a72448c18560f4fab, snapshot_sha2560584b198961b5997eaa0866919decf6d432a733d21e8b542d89b7b26b8df9e85. Manifiestos/dumps concordantes, sin modificar los originales para actualizar huellas.

El driver retiro maintenance.json **solo despues** de restores/CAS/terminal/verificaciones finales. Hijo y envoltorio revocaron F8/F9/F10/F11 en finally; **cero sellos** por inspeccion posterior, sin renovar ni reutilizar capturas. Verificacion independiente ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK confirma **head20261126_0010/67 tablas/11 releases terminales:10 succeeded y1 failed historico**. Propia release **complete/succeeded/version2/F11_LOCAL_VERIFIED**; nueve tablas F11 vacias/sin seeds, cero UUID/cero constraints sin validar, raiz DPAPI coincidente con original y seis archivos originales intactos. No modificaciones manuales de ledger ni mantenimiento; no otras releases creadas durante recuperaciones.

**API reabierta solo tras ese exito:** proceso23412 en127.0.0.1:8000, mediante el comando documentado siguiente, que quedo ejecutandose:

```bash
env -u PGPASSWORD -u OCOTE_RUN_PG_TESTS PYTHONPATH=backend backend/.venv/Scripts/python -m uvicorn app.main:create_app --factory --app-dir backend --host 127.0.0.1 --port 8000 --no-access-log
```

Entorno administrativo excluido al lanzar; propiedad/cwd/factory verificados por preflight Win32. **GET /api/v1/health/live200, ready con X-Health-Token200 y ready sin token403**, reales. Token cargado solo en memoria del monitor local, nunca enviado a Angular ni impreso/guardado. El arranque conserva el usuario SQL runtime y la configuracion existente.

**UI/proxy reales:** https://localhost:8443/200, main.js200 (19678 bytes/SHA256e7b209c21b5aa4d84a7e4536c8c9e33feb871723e7b48644fa110810253ad0ca), proxy live200 y ready sin token403;8445 cerrado. Se mantuvo el servidor Angular existentePID29768/checkout/--ssl, sin reiniciarlo. **TLS validado con CERT_REQUIRED y check_hostname=true**, certificado automatico local de Angular basic-ssl como ancla explicita en memoria; huella publica del servidor d05ed92909ca2a4f9a3d93243837a51994f020ed2db4e3bbef781024d1f9e747. No verify=False, --insecure, cambios de confianza global ni SSL/AUTH_ORIGIN/Secure. **Limite visible:** el navegador integrado compartido no confia en ese certificado autofirmado y fetch devuelve ERR_CERT_AUTHORITY_INVALID; no se aplico bypass ni se acredita E2E navegable por ese cliente. Los200 HTTPS anteriores son de cliente TLS con ancla local explicita, no de la confianza por defecto del navegador; resolver confianza de ese cliente es una actuacion separada del operador.

Prueba de salud guardada en service-verification.json/SHA256ffd7c0c0488ad5f3959914ad6180b46e13be4463e92788ef5760367a19909f03; prueba independiente de cierre/manifiestos/preservacion en closure-verification.json/SHA256e78ad9c13f77c44caa03ead188bd2bfed83081e878e39b23ed571aebd06fa050, misma carpeta privada. La evidencia de ejecucion original no se sobreescribe para agregar estas verificaciones. Perfil/tokens de navegador no se extrajeron; no identidades/configuraciones/proveedores inventados ni activados.

Gates previos conservados: **167 pruebas helper/Ruff/pip aprobados** en preparacion04; PG1 final536 aprobadas/0 fallidas/12 advertencias/918.73s y UUID2/26.99s del intento original; PG0433/103 omitidas y Angular213/build432.79kB/visual68 capturas-142 peticiones sinteticas anteriores. No se reejecutaron suites de negocio ni ensayos externos por documentar el cierre; el recovery04 acredita la restaurabilidad real que faltaba. Las pruebas locales/sinteticas no homologan OIDC/SAML/LDAP/GitHub/GitLab/webhooks/proveedores reales, custodia o ClamAV/cargas operativas, que siguen pendientes segun sus contratos.

Los nueve documentos rectores incorporan este cierre y sus limites. **0001-0010/evidencias inmutables; no repetir apply0010/recover04, crear mas UUID ni conectar como administrador sin nueva autorizacion y captura visible propia.** API queda disponible en loopback, UIHTTPS8443 existente y8445 cerrado. F11 cerrada local/sintetico/F12 bloqueada sin autorizacion/Setup Wizard y empaquetador in-house posteriores a F12.

### Preparacion F11 Intento04 Con Auditoria Integral (2026-11-26)

El titular autoriza correccion integral de f11_release.py/f11_recovery.py, auditoria de repositorio/dump/catalogo READ ONLY, gates locales y plan/huella04. **No autoriza ejecutar04 ni nueva captura, restores/UUID, DML/DDL, retirar mantenimiento, arrancar API o powershell.exe en esta preparacion.** Esta acta sustituye la preparacion03 como plan vigente; conserva fallos/evidencias01/02/03 y el origen aplicado0010. F11 abierta/F12 bloqueada/Setup Wizard y empaquetador in-house posteriores a F12. No se promete cierre antes del ensayo real.

**Correccion conjunta:** se habilita el fragmento constante completo/por elemento ya comprobado para **uq_f11_provider_name_scope, uq_f8_local_kind, guard_f11_integration y audit_f11_integration**. Misma lista/orden/tipos/operador, una ocurrencia, sin eliminar casts/parentesis generales ni permitir otros objetos. Resto del DDL literal y firmas/propiedades de indice/trigger/funcion guard se mantienen estrictos. Iteracion de indices ordenada para diagnosticos deterministas. Pares source_def/restored_def saneados se conservan tambien al fallar firmas/catalogo; diferencias genericas de indices incluyen sus DDL saneados. Otras secciones del snapshot siguen rechazandose, sin publicar filas o cuerpos de funciones.

**Auditoria de rutas reales del repositorio:** snapshot de f2_local, preservacion de f8_release, verificadores encadenados F9/F10/F11, boveda de f7_release, admin/roles/catalogo de f1_local, migraciones0001-0010 y secuencia completa de recover/restore_before/recorded/CAS/backup-terminal/final/finally. Helpers y revisiones anteriores solo leidos. Se verifico el delta de artefacto contra el manifiesto original: exactamente las tres herramientas F11 autorizadas; en este paso solo cambian f11_release/f11_recovery y sus pruebas, ademas de documentos.

**Alcance SQL:** ocoteAppDatabase/127.0.0.1:5432/PostgreSQL180004, sesiones runtime y migrador exclusivamente REPEATABLE READ READ ONLY/ROLLBACK. public es el unico esquema de aplicacion; pg_catalog/information_schema/pg_toast son del servidor, no codigo cliente auditado. Extensiones btree_gist1.8/plpgsql1.0; pg_restore --schema-only y --list sobre recorded.dump offline, sin destino ni SQL ejecutado. Inventario: **67 tablas/311 indices/186 triggers/245 funciones/1359 constraints/230 defaults/1 secuencia/0 vistas/0 politicas RLS**. Constraints:386 CHECK/159 FK/648 NOT NULL/67 PK/38 de trigger/60 UNIQUE/1 exclusion. No defaults con arrays TEXT; solo los cuatro objetos citados usan ese patron entre indices/triggers.

**Cruce de definiciones:** los386 CHECK de origen aparecen en el DDL del dump. Hay63 CHECK con arrays TEXT; el snapshot heredado compara sus propiedades estructuradas, no su texto SQL, por lo que esa reescritura textual no es un rebote de su comparador actual. Esta auditoria del DDL de entrada no se presenta como demostracion formal de semantica de cada CHECK restaurado. Los33 cuerpos no-C coinciden con el dump normalizando CRCRLF/CRLF del stdout Windows solo para inspeccion offline; **no se normalizan cuerpos guard en el comparador**, que siguen exactos. Las212 funciones C se inventarian como metadatos/extension; no se afirma auditar su codigo nativo. Los128 indices sin CREATE INDEX independiente corresponden a67 PK/60 UNIQUE/1 exclusion y aparecen como CONSTRAINT en el dump, no objetos faltantes. Defaults/columnas y funciones/triggers restantes conservan comparacion estricta; no se habilitan equivalencias nuevas sin evidencia.

**Lagunas de cobertura reforzadas, no relajaciones:** el snapshot heredado no incluia ACL completas, propietarios/atributos de seguridad de funciones, vistas o politicas. security_catalog agrega comparacion de diez secciones en restores recorded/terminal: relaciones/propietarios/RLS/opciones, rutinas/propietarios/lenguaje/SECURITY DEFINER/leakproof/strict/volatilidad/paralelismo/configuracion, grants de relaciones, columnas, funciones, esquema y por defecto, vistas, politicas y secuencias (estructura/cache/last_value, sin ocultar perdida de estado). Nombres simbolicos en vez de OIDs locales; ACL expandidas/ordenadas y defaults explicitos, opciones ordenadas. Discrepancias de seguridad fallan cerrado con nombres de secciones y hashes de ambos catalogos, sin filas/secretos/cuerpos arbitrarios. Se conservan ademas los pares DDL saneados de indices/triggers.

Lectores reales probados en READ ONLY con runtime y migrador: resultados identicos;379 relaciones/245 rutinas/**719 entradas ACL de relaciones/465 de rutinas/5 de esquema**,0 ACL de columnas/default,0 vistas/politicas,1 secuencia. Las178 entradas iniciales de information_schema.role_table_grants visibles para runtime no eran el total de ACL; ahora se compara el catalogo completo. Prueba **sintetica en memoria** con311 indices/186 triggers/245 funciones del catalogo real: reescribir simultaneamente solo los cuatro objetos pasa firmas/guardas reales, sin otras diferencias. No es restore real y no asegura propietarios/permisos de un destino aun inexistente.

**Grants/boveda:** verificadores efectivos F9/F10/F11 ejecutados sobre origen con todas las sesiones forzadas READ ONLY; aprobados. Descifrado de boveda con raiz DPAPI original y engine runtime/NullPool/default_transaction_read_only=on aprobado, sin imprimir secretos ni guardar valores descifrados. La verificacion de grants/boveda en los destinos reales sigue siendo bloqueante. Root y dumps originales no se regeneran.

**CAS/terminal:** estado exige intento/request/version/phase/head/manifiesto exactos y resto de releases terminales. UPDATE propio CAS sigue igual, sin Alembic ni reescribir ledger manualmente; backup/restore terminal y preservacion historica/conjunto de filas siguen bloqueantes. Riesgo operativo reforzado: se revalida **TTL>=900 segundos justo antes del CAS**, junto con identidad/catalogo legacy/raiz y catalogo de seguridad, y se verifica este ultimo otra vez tras terminal. Evita consumir CAS cuando el trabajo previo deja poco tiempo o cambio la seguridad. Si falla despues del CAS, puede haber ledger terminal con mantenimiento retenido: no revertirlo ni repetir automaticamente una herramienta que exige running/version1; requiere decision de contingencia. El ensayo local no elimina ese riesgo ni acredita un terminal real.

**Resultado de auditoria:** no otro bloqueo cosmetico confirmado aparte de los cuatro objetos. Riesgos reales de permisos/boveda, estado/locks/sesiones, espacio, tiempo de captura y cambios del origen conservan gates estrictos; varios se comprobaron en READ ONLY, otros requieren nueva captura/restore. No ampliar comparaciones para garantizar exito artificial ni afirmar que no puede existir otra diferencia en un destino no ensayado.

Evidencia nueva privada: **LOCALAPPDATA/OCOTE/f11-catalog-audit/36e815b2-e33f-4224-ba16-b8d02f88c1a8**. catalog-audit.json/SHA25612bbb9a97a08806be1c82861450f1dd625869fc7900a3391011e3f9639437eea contiene inventario/metadatos/hashes; sus flags iniciales de cuerpos no encontrados en stdout crudo se resuelven por cross-checks.json/SHA2566ed16175ff60303e2e857a8f4ea3f007204e89344d750de03f73ab6e3e3fb629 (saltos de linea, CHECK, indices de constraints, grants/boveda). validation.json/SHA256f65c43b976157d39740bfa7aa61c3baab0783228fdfd3c917657df539d11ca89 contiene huella/metadatos de seguridad y simulacion de cuatro objetos; security_catalog_sha256=f6e7d8fe1de16f5fa96d097bf34291326aebcfa578486097ffdc4d73e537a090. final-context.json/SHA256f32ce0746cffff823cf89078453cff5ccda7c53aaad8e98bf02cddd0f079a83a acredita alcance/esquemas/preservacion/contencion. No se modifica la evidencia original ni01/02/03.

**Gates:167 pruebas aprobadas/3 advertencias conocidas/8.73s**, Ruff backend y pip check aprobados. Cobertura conjunta de los cuatro objetos, delta real F8, negativos estructurales/casts/guardas/seguridad/ACL/vistas/politicas/secuencias, otras secciones estrictas, diagnosticos saneados, falta de TTL/cambios de catalogo antes del CAS y seguridad alterada antes/despues con mantenimiento conservado. El unico cambio posterior de prueba fue dividir una linea por E501, sin cambio de comportamiento; Ruff reejecutado aprobado. PG1536/0 fallidas, PG0433/103 omitidas y Angular213/build432.79kB/visual68-142 anteriores permanecen historicos, no reejecutados ni evidencia de cierre.

**Nueva --approved-tools-sha256:bf0fd41e175df976518c349555078a2a807f90b80bf3d9f9f329bd66a085a9b4**, SHA256 del JSON canonico de los tres hashes: f11_release=bf24cd254d69d9382b04081c3cfba8a299e9cc336290adece47ac6123dd19ced; f11_recovery=e0364b79baa9b5423d3bc9e862fe3f595f6719f73084ae140fb1e49eabf1f4a5; f11_local=feeb1001f1efaeb4ac7d25f0c1414b3bdc644ba93905ce35f2092e9c5ca8af1d (sin cambios en esta preparacion). verify_tools aprueba el delta respecto al manifiesto original intacto. Huella03 historica/no reutilizable para04.

**Contencion:** head0010/67 tablas/11 releases (9 succeeded/1 failed/1 running), propia validation/running/version1/result_codeNULL; cero constraints sin validar/cero UUID/sellos F8-F11, API8000 sin listener, mantenimiento SHA256a345e12ec84b5c0f62f5194199b496c43d6589cd1fedc0a794e5fa7c49d436f6 intacto. Raiz/seis archivos originales y before/recorded/events/manifest de01/02/03 con hashes preservados. Directorio intento-0010-04 ausente/no creado, ninguna tarea ni captura/recovery lanzados. Sin salud HTTP nueva, reinicios UI/servicios ni cambio de SSL/AUTH_ORIGIN/Secure.

**Esperar nueva captura visible del titular y confirmacion explicita para04.** Tarea OCOTE F11: credencial administrativa, entrada directa sin eco/DPAPI F11 propio/TTL60min, nunca por chat ni renovacion/reutilizacion silenciosa. Tras la confirmacion: preflight offline de huella/evidencia/directorio04 ausente/mantenimiento/cero residuos/API detenida, init-dev --check no destructivo y gates de estado/TTL del driver. Comando preparado, **NO ejecutado**:

```bash
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.f11_local recover \
	--original "$LOCALAPPDATA/OCOTE/f11-final-gates/d9bb0eab-0eec-4831-a681-79eaa500f357/f11-2fa9dc8d-7028-4f24-8000-f468897b0bb4" \
	--artifacts "$LOCALAPPDATA/OCOTE/f11-recovery/intento-0010-04" \
	--approved-tools-sha256 bf0fd41e175df976518c349555078a2a807f90b80bf3d9f9f329bd66a085a9b4
```

Futuro recover: before sin upgrade, restores UUID reales recorded/terminal, grants/boveda/preservacion y catalogos, CAS propio y todos los checks antes de retirar mantenimiento, revocacion finally F8-F11/cero residuos. No reaplicar0010/driver source0009. Fallo conserva evidencia/mantenimiento y detiene, sin ampliar reglas o renovar sellos. API/salud/cierre solo tras exito y dentro de la autorizacion futura correspondiente. **F11 abierta/F12 bloqueada/Setup Wizard y empaquetador in-house posteriores a F12.**

### Recuperacion F11 Intento03 Bloqueada En Indice F8 (2026-11-26)

El titular confirmo **nueva credencial sellada** y autorizo intento-0010-03 sobre0010 con huella **8f91cc1fe86fbfd41f1142c4fb65cb97314d135f7bd77c50e68938835d6c3339**; arranque API/salud/cierre documental condicionados al exito. Se ejecuto el comando exacto documentado sin reaplicar0010 ni powershell.exe. **Fallo antes de CAS/terminal: F11 no cerrada.** Esta acta sustituye la preparacion03 en lo actualizado; conserva evidencia original y01/02. F12 bloqueada y Setup Wizard/empaquetador in-house posteriores a F12.

Preflight offline: huella exacta/evidencia original/mantenimiento propio intactos, solo sello F11 nuevo, API8000 sin listener y directorio03 ausente. init-dev --check aprobo PostgreSQL18.4/127.0.0.1:5432/ocoteAppDatabase sin cambios ni seeds. El driver preflight confirmo8443 abierto/8445 cerrado; no son pruebas HTTP ni cierre UI. Se ejecuto tools.f11_local recover hacia03; no final-gates ni driver source0009. Ninguna herramienta/huella/revision aplicada se modifico durante el intento ni al recibir el fallo.

**Evidencia privada nueva:** LOCALAPPDATA/OCOTE/f11-recovery/intento-0010-03/f11-recovery-04f9103b-6896-44ce-8b8a-ea1004646579, recovery.txt en el directorio padre. Vinculada a release2fa9dc8d-7028-4f24-8000-f468897b0bb4/request93731b27-42a7-4e5f-b3b7-181b6ce4c267 originales. recovery-manifest.json:17306 bytes/SHA256b4b562625171e6bb8f6cdd434fa9d9591f848341b2cca683bfca92002a28cf23; events.jsonl:1697 bytes/SHA25660c2b261766b045bd87902d3202d464a7b2a23a40b2dbaa4769f219443652ffe. Copias before.dump442470 bytes/SHA2566f0752086ccf2700c4d4ccdd0711240c22d84fc9cc8e87943fcea7f653b49629 y recorded.dump530346 bytes/SHA256d2d92fd8196e1d106c1849212980992b58f0addcf64e7cabed926deb6f8deee8 coinciden con originales; no se sobrescribieron intentos anteriores.

Eventos UTC2026-11-27 (aun2026-11-26 local CST): **00:46:36.708485Z before restaurado sin upgrade**;00:46:37.394004Z inicio pg_restore recorded;00:46:39.753279Z inicio snapshot_compare;**00:46:40.220266Z RESTORED_INDEX_DEFINITION_DIFFERS/uq_f8_local_kind**;00:46:40.532555Z f11_recovery_failed/maintenance_retained=true. Codigo1. Se completo pg_restore recorded, pero no comparacion integral/grants/boveda posteriores/recorded-manifest; no CAS ni terminal. No inferir del primer error que el indice F11 o los triggers hayan sido aprobados, ni reconstruir retrospectivamente sus definiciones de01/02.

**Delta literal ahora observado y conservado en ambos eventos de fallo, solo metadatos saneados.** source_def:

```sql
CREATE UNIQUE INDEX uq_f8_local_kind ON public.integration_configs USING btree (kind) WHERE ((kind)::text = ANY ((ARRAY['local_storage'::character varying, 'clamav'::character varying])::text[]))
```

restored_def:

```sql
CREATE UNIQUE INDEX uq_f8_local_kind ON public.integration_configs USING btree (kind) WHERE ((kind)::text = ANY (ARRAY[('local_storage'::character varying)::text, ('clamav'::character varying)::text]))
```

En este objeto se observa cast VARCHAR[]->TEXT[] del array completo frente a casts VARCHAR->TEXT por elemento. No se observa otra diferencia literal en esos dos DDL. La preparacion anterior habilito esa forma **exclusivamente para uq_f11_provider_name_scope**, no F8 ni triggers; por ello03 la rechaza al comparar uq_f8_local_kind. El diagnostico nuevo ya no oculta ese delta, pero **no autoriza ampliar el alcance ni omitir firmas/propiedades del catalogo**. Correccion de F8 en el comparador propio F11 y revision de escenarios de los triggers conocidos requieren nueva decision/pruebas/huella antes de otra captura. Helpers y migraciones F8 siguen inmutables. No ajustar reglas ni renovar sellos dentro del intento fallido.

Finally del hijo y envoltorio revoco F8/F9/F10/F11; inspeccion posterior confirma **cero sellos**. Verificacion independiente exclusivamente **ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK** confirma ocoteAppDatabase/127.0.0.1:5432, **head20261126_0010/67 tablas/11 releases (9 succeeded/1 failed historico/1 running)**. Propia release permanece **validation/running/version1/result_codeNULL**, sin CAS ni mutacion manual. **Cero UUID y cero constraints sin validar**, raiz DPAPI coincidente con original/seis archivos originales y huella aprobada intactos; sin destinos temporales residuales.

**maintenance.json presente/SHA256a345e12ec84b5c0f62f5194199b496c43d6589cd1fedc0a794e5fa7c49d436f6/API8000 sin listener** tras el fallo. No se arranco API, retiro mantenimiento ni sondeo HTTP de cierre; la condicion de exito no se cumplio. No afirmar200 live/ready/UI o403 ready; SSL/AUTH_ORIGIN/Secure y UI no se cambiaron.135 pruebas/Ruff/pip de preparacion y PG1536/0 fallidas, PG0433/103 omitidas y Angular213/build432.79kB/visual68-142 anteriores permanecen historicos, no certifican restore completo ni homologacion.

Los nueve documentos registran el bloqueo real en lugar del cierre condicionado no alcanzado. **Esperar nueva decision de correccion/validacion antes de otra captura visible y otro directorio de intento;03 no es reutilizable.** No ejecutar recovery/UUID/administracion adicional ni abrir API con la captura consumida. F8-F10 cerradas/F11 abierta/F12 bloqueada/Setup Wizard y empaquetador in-house posteriores a F12.

### Preparacion F11 Intento03 Con Diagnostico DDL (2026-11-26)

El titular autoriza diagnostico READ ONLY/dump, correccion acotada del comparador para **uq_f11_provider_name_scope**, diagnostico DDL saneado, gates locales y nueva huella/plan03. **No autoriza ejecutar03, capturar/renovar sellos, crear/restaurar UUID, retirar mantenimiento, arrancar API ni usar powershell.exe en esta preparacion.** Esta acta sustituye la preparacion/huella anterior para futuras operaciones, no borra los fallos01/02 ni acredita cierre.0001-0010, ledger, datos/configuracion, helpers anteriores, scripts/logos/dependencias/locks y evidencias originales permanecen sin modificar. F11 abierta/F12 bloqueada/Setup Wizard y empaquetador posteriores a F12.

**Inspeccion exacta permitida:** pg_restore --schema-only --file=- sobre recorded.dump, sin destino/conexion administrativa ni ejecucion del SQL. Consulta independiente con ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK a pg_indexes.indexdef, pg_get_expr(indpred,indrelid), pg_get_expr(indexprs,indrelid) y pg_index en ocoteAppDatabase/127.0.0.1:5432. **El CREATE UNIQUE INDEX del dump coincide literalmente con el catalogo actual**, omitiendo solo el terminador del archivo SQL para comparar. Texto observado:

```sql
CREATE UNIQUE INDEX uq_f11_provider_name_scope ON public.integration_configs USING btree (provider, lower((name)::text), scope_kind, department_id) NULLS NOT DISTINCT WHERE ((kind)::text = ANY ((ARRAY['sso'::character varying, 'devops'::character varying, 'outgoing_webhook'::character varying])::text[]))
```

indexprs=`lower((name)::text)`; indpred es la clausula WHERE anterior; unique/NULLS NOT DISTINCT=true, indkey11/0/13/14, cuatro claves btree. No hay coalesce ni cambio observado de claves, parentesis de lower o columnas entre dump y catalogo. **Limite ineludible:** el destino restaurado02 ya fue eliminado y su DDL no se guardo. Estos dos textos no reconstruyen ese tercer texto; no permiten afirmar la causa literal exacta de RESTORED_INDEX_DEFINITION_DIFFERS ni que una variante concreta fuese la rechazada. La deficiencia demostrada es que ese error no conservaba ambas definiciones. No se repite restore para investigarlo con una captura consumida.

**Equivalencia nueva, acotada y comprobada, no causa historica demostrada:** el comparador anterior no reconocia casts VARCHAR->TEXT por elemento. SELECT en READ ONLY confirma igualdad de arrays y pg_typeof=text[] para el array observado y esta forma adicional:

```sql
ARRAY[('sso'::character varying)::text, ('devops'::character varying)::text, ('outgoing_webhook'::character varying)::text]
```

Misma tabla de verdad: false para local_storage/clamav/object_storage/unknown; true para sso/devops/outgoing_webhook; NULL para NULL. Se habilita ese fragmento literal, con una sola ocurrencia/lista/orden/tipos/operador exactos, **solo al comparar uq_f11_provider_name_scope**. No se habilita en F8, triggers u objetos desconocidos; no se eliminan casts o parentesis de expresiones generales. Todo el resto del DDL sigue comparandose literalmente. No se permiten upper/coalesce, claves distintas/reordenadas, NULLS DISTINCT, otro operador/kind/lista/cast o clausulas extra.

Se mantienen las firmas reales de unicidad/validez/ready/primary/NULLS, numero/orden de columnas/expresiones, opclasses/collations/options, btree/tabla/expresion lower exacta y verdad del predicado. Tambien estado inmediato/exclusion/live/replica/cluster, reloptions/tablespace/indexprs; los catalogos se comprueban aunque el texto coincida. No se reemplaza la comprobacion estricta por seis resultados booleanos ni se acepta DDL arbitrario por parecer equivalente.

**Diagnostico futuro:** RESTORED_INDEX_DEFINITION_DIFFERS/SEMANTICS_DIFFER/CATALOG_DIFFERS incluyen **source_def/restored_def** saneados. RESTORED_TRIGGER_DEFINITION_DIFFERS incluye trigger_definitions con ambos DDL de los triggers F11 conocidos; fallos de catalogo de esos triggers tambien llevan el par. Solo se toma metadata de indices/triggers del snapshot, nunca rows ni cuerpo de funciones. Literales conocidos de kind/arrays se preservan para revelar casts/parentesis; literales ajenos se sustituyen por '[REDACTED]', incluidas cadenas E con escapes. Se conservan los hashes existentes de definiciones de triggers. No se registran secretos, SQL arbitrario de la aplicacion ni stderr crudo. Triggers desconocidos siguen fallando cerrado sin publicar argumentos arbitrarios.

Evidencia nueva privada **LOCALAPPDATA/OCOTE/f11-comparator-diagnostics/e8a434d3-32ba-4c5f-bf17-fd1417c69c81**: catalog-dump.json/SHA256c6f32a4e63b79c615c87d348411b419a8a920adeda8c30f4ba79e8b9f4258ee3 contiene DDL/catalogo/tabla de verdad y declara historical_restored_def_available=false; validation.json/SHA25635dbeecc81b9038ae94a1db039bbe28878422d73f79aa4e2171e4320366282d6 contiene nueva huella/preservacion/contencion. **Comprobacion sintetica en memoria con lectores de catalogo real:** sustituir solo el array del indice F11 por la forma por elemento pasa las firmas/propiedades reales; reporta unicamente ese indice. No es restore real, no prueba recorded/terminal ni homologa proveedor/cliente. La recuperacion03 podria rechazar otra diferencia no observada; entonces el DDL saneado permitira verla sin modificar reglas durante el intento.

**Gates locales:135 pruebas aprobadas/3 advertencias conocidas/3.49s** en test_f11_local.py; Ruff backend y pip check aprobados. Cobertura: DDL de proveedor observado y forma adicional comprobada; negativos de UNIQUE/NULLS/lower-coalesce/claves/orden/kind/operadores/casts/WHERE; propiedades pg_index, cambios de firma, ambos DDL en journal sin filas, literales desconocidos y escapes saneados, guardas anteriores. Solo f11_release.py y test_f11_local.py cambian en codigo durante esta tarea; no migraciones ni dependencias. Gates PG1536/0 fallidas, PG0433/103 omitidas y Angular213/build432.79kB/visual68-142 anteriores conservados, no reejecutados ni evidencia de cierre.

**Nueva --approved-tools-sha256:8f91cc1fe86fbfd41f1142c4fb65cb97314d135f7bd77c50e68938835d6c3339**, calculada como SHA256 del JSON canonico de los tres hashes y verificada por verify_tools contra el manifest original intacto. tools.f11_release:22d88259f85d150fc50439f07ec67e3904ac097d98d9ba875410a0950133e48e; tools.f11_local:feeb1001f1efaeb4ac7d25f0c1414b3bdc644ba93905ce35f2092e9c5ca8af1d; tools.f11_recovery:33a334c2c34e8c5786589b1b86b6384133ec66b84367ddb0df260c7fa72b73e8. Las dos ultimas no cambiaron en esta preparacion. La huella antigua47485238 queda historica para02; nunca reutilizar el directorio01/02 o alterar sus manifiestos/dumps/events.

Contencion verificada: seis archivos originales y before/recorded/events/manifest de01/02 con hashes intactos; **maintenance.json presente/SHA256a345e12ec84b5c0f62f5194199b496c43d6589cd1fedc0a794e5fa7c49d436f6/API8000 sin listener/cero sellos F8-F11/cero bases UUID**. Consulta runtime READ ONLY/ROLLBACK mantiene propia release validation/running/version1/result_codeNULL; sin escrituras. Ultimo inventario completo del post02:0010/67 tablas/11 releases (9 succeeded/1 failed/1 running), conservado, no un nuevo inventario de datos de negocio. Directorio intento-0010-03 confirmado ausente y no creado; ninguna tarea authorize/recover lanzada. No salud HTTP nueva ni reinicio UI/servicios.

**Esperar nueva captura visible y confirmacion del titular.** El titular debe ejecutar OCOTE F11: credencial administrativa, entrada directa sin eco/DPAPI F11 propio/TTL60min y confirmar sellado/ejecucion03, nunca secreto por chat ni renovacion/reutilizacion silenciosa. Despues revalidar huella/evidencia/mantenimiento/contexto/cero residuos/API detenida, init-dev --check no destructivo y TTL disponible>=900s. Comando preparado, **NO ejecutado**:

```bash
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.f11_local recover \
	--original "$LOCALAPPDATA/OCOTE/f11-final-gates/d9bb0eab-0eec-4831-a681-79eaa500f357/f11-2fa9dc8d-7028-4f24-8000-f468897b0bb4" \
	--artifacts "$LOCALAPPDATA/OCOTE/f11-recovery/intento-0010-03" \
	--approved-tools-sha256 8f91cc1fe86fbfd41f1142c4fb65cb97314d135f7bd77c50e68938835d6c3339
```

Ese futuro recover debe verificar before sin upgrade, recorded y terminal mediante restores UUID reales, grants/boveda/preservacion, CAS propio y todos los checks antes de retirar mantenimiento; revocacion finally F8-F11 y cero UUID/sellos. No reaplicar0010 ni driver source0009. Si falla, conservar mantenimiento/evidencia y detenerse sin cambiar la huella/reglas o pedir renovacion silenciosa. API/cierre solo tras exito y dentro de la autorizacion futura correspondiente. **F11 no cerrada/F12 bloqueada/Setup Wizard y empaquetador posteriores a F12.**

### Recuperacion F11 Intento02 Bloqueada En Indice (2026-11-26)

El titular confirmo otra **captura nueva sellada** y autorizo exclusivamente intento-0010-02 con huella **47485238e2591371886dd77f9716559c9dfad8f83bca6d24be3042633350c9bf**, head0010 sin reaplicarla ni usar powershell.exe. Arranque API/salud/cierre documental estaban condicionados al exito. Se ejecuto el comando aprobado; **fallo antes de CAS/terminal, F11 no cerrada**. Esta acta sustituye la preparacion anterior en lo actualizado y conserva todos los intentos/evidencias. F12 bloqueada y Setup Wizard/empaquetador in-house posteriores a F12.

Preflight offline confirmo huella exacta, seis archivos de evidencia original intactos, mantenimiento propio con SHA256 intacto, solo captura F11 nueva presente/API8000 sin listener y directorio02 ausente. init-dev --check aprobo PostgreSQL18.4/127.0.0.1:5432/ocoteAppDatabase sin cambios ni seeds. tools.f11_local recover se ejecuto con nuevo directorio02 y la huella explicita; no final-gates ni driver source0009. Ninguna herramienta/revision/huella se modifico durante el intento ni tras su fallo.

Evidencia nueva privada: `LOCALAPPDATA/OCOTE/f11-recovery/intento-0010-02/f11-recovery-03efc9a4-283a-4564-8fde-ca38b62bbde8`; recovery.txt en el directorio padre. Vinculada a release **2fa9dc8d-7028-4f24-8000-f468897b0bb4** y request93731b27-42a7-4e5f-b3b7-181b6ce4c267 originales. recovery-manifest.json:17306 bytes/SHA2568cbb6b50d18770e34cdf2295ddd4a7081144f7d9b476980baf4c9db25f1e958c; events.jsonl:849 bytes/SHA256b97761ce2c18bd1cde7547c0cbbfd380d896bf22a723fdadff02502a37eecc39. Copias before.dump442470 bytes/SHA2566f0752086ccf2700c4d4ccdd0711240c22d84fc9cc8e87943fcea7f653b49629 y recorded.dump530346 bytes/SHA256d2d92fd8196e1d106c1849212980992b58f0addcf64e7cabed926deb6f8deee8 coinciden con originales; no se sobrescriben01 ni evidencia original.

Eventos UTC2026-11-27 (aun2026-11-26 local CST): **00:31:52.466810Z before restaurado sin upgrade**, con grants F10/boveda/preservacion contra0010;00:31:53.188327Z inicio pg_restore recorded;00:31:56.035750Z inicio snapshot_compare;**00:31:56.531077Z RESTORED_INDEX_DEFINITION_DIFFERS, index=uq_f11_provider_name_scope**;00:31:56.780353Z f11_recovery_failed/maintenance_retained=true. Codigo1. Se completo pg_restore recorded pero no su comparacion integral, grants/boveda posteriores ni recorded-manifest; no CAS ni terminal. No declarar exito de otros indices/triggers ni equivalencia de la definicion rechazada por este resultado.

Las96 pruebas locales y los checks READ ONLY de la preparacion no reprodujeron la definicion efectiva de ese destino restaurado. El gate real **rechaza** el par antes de aceptarlo; no se deben ampliar reglas ni omitir la comparacion para forzar exito. Este diagnostico conserva nombre/codigo, no ambos textos de la definicion rechazada; **no permite afirmar que solo es una variante textual ni reconstruir su delta literal exacto**. Una correccion posterior requiere decision explicita y evidencia suficiente/saneada de ambas definiciones antes de nuevas equivalencias, pruebas/huella propias y otra captura visible. No reutilizar la captura consumida ni renovar silenciosamente.

Finally de hijo y envoltorio revoco F8/F9/F10/F11; **cero sellos** por inspeccion posterior. Verificacion independiente exclusivamente **ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK** confirma ocoteAppDatabase/127.0.0.1:5432, **head20261126_0010/67 tablas/11 releases:9 succeeded,1 failed historico,1 running**. Propia release permanece **phasevalidation/statusrunning/version1/result_codeNULL**, sin mutacion del ledger. **Cero bases UUID, cero constraints sin validar**, raiz DPAPI coincidente con original y seis archivos originales/huella aprobada intactos; no quedan destinos temporales creados por02.

**Mantenimiento propio presente/SHA256 a345e12ec84b5c0f62f5194199b496c43d6589cd1fedc0a794e5fa7c49d436f6/API8000 sin listener** tras el fallo. No arranque API, retirada manual ni sondeos HTTP de cierre; la condicion de exito para esos pasos no se cumplio. No se afirma200 live/ready/UI ni403 ready;8443 abierto/8445 cerrado fue el resultado TCP del preflight, sin reinicio UI o cambio de SSL/AUTH_ORIGIN/Secure. PG1536/0 fallidas, PG0433/103 omitidas y Angular213/build432.79kB/visual68-142 anteriores conservados, no evidencia de cierre.

Los nueve documentos rectores registran este bloqueo real, no el cierre solicitado que no puede acreditarse. Sin nueva decision y captura visible posterior a correccion validada no ejecutar mas administracion/UUID/recovery ni abrir API.02 es evidencia cerrada de fallo, no directorio reutilizable. F8-F10 cerradas/F11 abierta/F12 bloqueada; sin homologacion por gates sinteticos ni recuperacion integral pendiente falseada.

### Comparador F11 Corregido Y Validado Localmente (2026-11-26)

El titular autoriza diagnostico/correccion acotada de indexes/triggers y calculo de nueva huella, **sin ejecutar recovery ni crear/restaurar UUID, retirar mantenimiento, arrancar API o usar powershell.exe**. Solo se consulta el catalogo real mediante ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK y se inspecciona el dump offline. No se modifican0001-0010, ledger, datos, configuracion, dependencias o evidencia original/fallida. F11 permanece abierta/F12 bloqueada/Setup Wizard-empaquetador posteriores a F12. Esta acta sustituye la hipotesis de solo indices y el anterior comando/huella como preparacion vigente, no borra el intento fallido.

**Diagnostico observado y limite exacto.** events.jsonl del intento854afd3d-5167-44f0-8b13-ac72fcd34240 conserva secciones indexes/triggers y nombres de los dos indices, pero no definiciones ni snapshot del destino restaurado. Los destinos UUID ya fueron eliminados y no se recrean en este paso. Por tanto **no se puede recuperar ni presentar como observado el delta literal exacto de aquel snapshot restaurado**. El catalogo actual y recorded.dump coinciden en los arrays VARCHAR coercionados a TEXT siguientes; se identifican como objetos con ese predicado los indices uq_f8_local_kind/uq_f11_provider_name_scope y los triggers guard_f11_integration/audit_f11_integration. Su identificacion por catalogo y reproduccion sintetica no sustituye observar un nuevo restore real.

Texto exacto del array de proveedores observado en el dump/catalogo y dos formas canonicamente equivalentes comprobadas con PostgreSQL18.4 en READ ONLY:

```sql
(ARRAY['sso'::character varying, 'devops'::character varying, 'outgoing_webhook'::character varying])::text[]
ARRAY['sso'::text, 'devops'::text, 'outgoing_webhook'::text]
'{sso,devops,outgoing_webhook}'::text[]
```

EXPLAIN (VERBOSE, FORMAT JSON, COSTS OFF) de las tres formas produce el mismo plan y condicion `((integration_configs.kind)::text = ANY ('{sso,devops,outgoing_webhook}'::text[]))`. SELECT confirma false para local_storage/clamav/object_storage/unknown, true para sso/devops/outgoing_webhook y NULL para NULL. El indice F8 contiene el array observado `(ARRAY['local_storage'::character varying, 'clamav'::character varying])::text[]`; su comparacion solo admite las tres representaciones constantes correspondientes a esos dos valores, conservando su firma historica. No ampliar listas/tipos/predicados ni normalizar texto SQL general.

Los dos WHEN observados tienen forma `WHEN (((new.kind)::text = ANY (...)))`. Catalogo: guard_f11_integration es BEFORE INSERT OR UPDATE/ROW, tgtype23, no diferible y llama public.guard_f11_integration(); audit_f11_integration es CONSTRAINT AFTER INSERT OR UPDATE/ROW, tgtype21, DEFERRABLE INITIALLY DEFERRED y llama public.audit_f8_record(). Ambos tgenabled=O, sin argumentos, columnas UPDATE OF ni tablas de transicion. La cualificacion public de funciones en el DDL del dump no demuestra una discrepancia entre snapshots; no se elimina como normalizacion.

**Correccion:** solo tools.f11_release y test_f11_local.py cambian en este paso. Reemplazo literal de `= ANY (<array constante conocido>)` por su misma representacion TEXT constante, una sola ocurrencia; conserva el resto del SQL byte a byte. Se aplica exclusivamente a los dos indices y dos triggers citados, no a otros objetos/listas/operadores. Se comprueba igualdad de conjuntos de indices y definiciones completas de triggers; cambios de expresion, UNIQUE/NULLS, WHEN/NEW/OLD, funcion, alcance, temporizacion o diferibilidad abortan. Se conserva rechazo a cualquier seccion ajena y funciones/filas diferentes. No regex para quitar casts/guards indiscriminadamente.

La firma de indices previa sigue vigente y se agregan estado inmediato/exclusion/live/replica/cluster, opciones/tablespace y expresiones. Para triggers se comparan tabla/esquema/tipo/habilitacion/diferibilidad/columnas/argumentos/tablas de transicion/parent/constraint/index, funcion/esquema/cuerpo exacto/propietario/security-definer/configuracion y tipo/collation de kind; se validan ademas los valores fijos esperados. **Se consulta catalogo incluso cuando el snapshot textual coincide**, para no omitir un trigger deshabilitado o cambio de funcion/configuracion. Triggers desconocidos no pueden aprovechar equivalencia de arrays. Diagnosticos futuros incluyen nombres y SHA256 de definiciones de triggers distintas, sin SQL arbitrario/filas/secretos.

Comprobacion adicional permitida con catalogo READ ONLY: comparacion del snapshot de catalogo consigo mismo pasa; sustitucion **sintetica en memoria** por la forma TEXT constante produce solo los dos indices y dos triggers anteriores y pasa con las propiedades reales. Esto valida lectores/catalogo y equivalencia acotada, **no es restore ni confirma retrospectivamente el texto del destino fallido**. No nuevo PG1/DDL/administracion/proveedores ni homologacion.

**Validacion local:96 pruebas aprobadas/3 advertencias conocidas/3.54s**, Ruff aprobado. Cobertura adicional: tres representaciones, rechazos de diferencias reales de indices/WHERE/WHEN/funcion/timing/diferibilidad/ROW, veinte cambios de catalogo/guardas aun con snapshot igual, indices ausentes y triggers desconocidos. Existing gates PG1536/0 fallidas, PG0433/103 omitidas y Angular213/build432.79kB/visual68-142 se conservan como evidencia anterior, no de esta correccion ni de un recovery final.

Nueva huella calculada/verificada del conjunto de herramientas: **47485238e2591371886dd77f9716559c9dfad8f83bca6d24be3042633350c9bf**. Composicion SHA256: tools.f11_local feeb1001f1efaeb4ac7d25f0c1414b3bdc644ba93905ce35f2092e9c5ca8af1d; tools.f11_recovery33a334c2c34e8c5786589b1b86b6384133ec66b84367ddb0df260c7fa72b73e8; tools.f11_release1e0203e3e6b1e672db8d14a1e3f08688ec876db2b1aecec401cfa2bf37079686. Las dos primeras no cambiaron; el manifiesto original sigue sin editarse y el delta autorizado respecto a el sigue limitado a esas tres herramientas. La autorizacion actual permite registrar esta huella nueva, no consumir una captura inexistente ni ejecutar recovery aun.

Contencion verificada: **cero sellos F8/F9/F10/F11**, mantenimiento propio intacto/SHA256 a345e12ec84b5c0f62f5194199b496c43d6589cd1fedc0a794e5fa7c49d436f6 y API8000 sin listener; conteo UUID0 por SELECT/ROLLBACK, sin crear/eliminar destinos en este paso. Los seis archivos originales y los hashes del manifiesto/events del intento fallido siguen intactos. Ultimo ledger comprobado en el intento previo:0010/67 tablas/11 releases/propia validation-running-version1; no se vuelve a mutar ni se presenta una nueva comprobacion de filas de negocio. No salud HTTP nueva ni retirada/reinicio manuales.

**Listo localmente; esperar captura del titular.** No se lanzo authorize ni la tarea. Tras ejecutar el titular `OCOTE F11: credencial administrativa` y confirmar una nueva captura DPAPI/contexto F11 propio/TTL60min/sin eco, nueva autorizacion de ejecucion, revalidar contexto y usar **directorio nuevo intento-0010-02** (confirmado ausente). Conservar01 y sus evidencias; no reutilizar sellos, huella vieja ni driver source0009. Comando preparado, **no ejecutado en este paso**:

```bash
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.f11_local recover \
	--original "$LOCALAPPDATA/OCOTE/f11-final-gates/d9bb0eab-0eec-4831-a681-79eaa500f357/f11-2fa9dc8d-7028-4f24-8000-f468897b0bb4" \
	--artifacts "$LOCALAPPDATA/OCOTE/f11-recovery/intento-0010-02" \
	--approved-tools-sha256 47485238e2591371886dd77f9716559c9dfad8f83bca6d24be3042633350c9bf
```

Ese futuro recovery sigue exigiendo restores aislados before/recorded/terminal sin reaplicar0010, preservacion/grants/boveda, CAS propio y mantenimiento hasta todos los checks, revocacion finally F8-F11. Fallo conserva mantenimiento/evidencia y exige otra decision, no renovacion silenciosa. No declarar F11 cerrada ni arrancar API por las pruebas locales.

### Recuperacion F11 Bloqueada En Recorded (2026-11-26)

El titular confirmo **nueva captura sellada** y autorizo ejecutar la contingencia preparada sobre0010, con arranque API/salud/cierre documental solo si aprueba. La autorizacion se ejecuto sin powershell.exe ni reaplicar0010. Esta acta sustituye la preparacion anterior en lo actualizado: **F11 no cerrada**, F12 bloqueada y Setup Wizard/empaquetador in-house posteriores a F12. No se convierte el fallo en cierre por documentarlo.

Preflight offline confirmo huella exacta aprobada **2765708c5a56634b0a9bdcc7713e5f6b8f0d843c4c26d55d0d179f91526773c7**, seis archivos de evidencia original intactos, mantenimiento propio/API8000 detenida y solo sello F11 nuevo presente. init-dev --check aprobo PostgreSQL18.4/127.0.0.1:5432/ocoteAppDatabase sin cambios ni seeds. Se ejecuto el comando documentado tools.f11_local recover con directorio nuevo intento-0010-01; no final-gates ni driver source0009. Ninguna herramienta/huella/revision aplicada se modifico durante esta ejecucion.

Evidencia nueva privada: `LOCALAPPDATA/OCOTE/f11-recovery/intento-0010-01/f11-recovery-854afd3d-5167-44f0-8b13-ac72fcd34240`; salida saneada en recovery.txt del directorio padre. Vinculada a release **2fa9dc8d-7028-4f24-8000-f468897b0bb4** y request93731b27-42a7-4e5f-b3b7-181b6ce4c267 originales. recovery-manifest.json:17306 bytes/SHA256 b698da6dac3facb1305c6b01f03ae1770da54c6fbebda69bad49493a3afd3330. events.jsonl:955 bytes/SHA256 e6030dd38d758bc5da54e51bb49657eb53f19ac3d65f9b4bab91bc5bdba75928. Se preservan tambien copias before.dump442470 bytes/SHA2566f0752086ccf2700c4d4ccdd0711240c22d84fc9cc8e87943fcea7f653b49629 y recorded.dump530346 bytes/SHA256d2d92fd8196e1d106c1849212980992b58f0addcf64e7cabed926deb6f8deee8; coinciden con los originales, no los sustituyen.

Eventos UTC del2026-11-27 (aun2026-11-26 local CST): **00:10:19.646076Z before restaurado sin upgrade**, grants F10/boveda y preservacion posterior contra0010 aprobados;00:10:20.521222Z inicio pg_restore recorded;00:10:23.423911Z inicio snapshot_compare;**00:10:24.079756Z RESTORED_SNAPSHOT_DIFFERS**;00:10:25.027322Z f11_recovery_failed/maintenance_retained=true. Codigo de salida1. Diagnostico saneado exacto: secciones **indexes y triggers**; indices diferentes **uq_f11_provider_name_scope y uq_f8_local_kind**. El pg_restore recorded alcanzo la comparacion, pero eso **no acredita su verificacion integral**: no hay recorded-manifest nuevo, no se verificaron sus etapas posteriores grants/boveda y no se alcanzo terminal ni CAS.

La recuperacion confirma que la hipotesis de solo indices era insuficiente: el comparador preparado admite equivalencias de dos indices tras sus pruebas, pero **rechaza cualquier diferencia de triggers antes de aceptarlos**. Las diferencias de triggers no se han probado equivalentes ni se han identificado individualmente en este diagnostico; no afirmar corrupcion ni normalizar/omitir definiciones para forzar exito. Se necesita nueva decision para diagnostico/correccion acotada del comparador, pruebas y huella aprobada; no recalcular y aceptar hashes silenciosamente.0001-0010 y evidencias originales permanecen inmutables.

Revocacion finally ejecutada en hijo y envoltorio, sin renovacion/reutilizacion; **cero sellos F8/F9/F10/F11** por inspeccion posterior. Verificacion posterior independiente exclusivamente **ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK** confirma identidad ocoteAppDatabase/127.0.0.1:5432, **head20261126_0010/67 tablas/11 releases:9 succeeded,1 failed historico,1 running**. Propia release continua **phasevalidation/statusrunning/version1/result_codeNULL**; no hubo cambio de ledger. **Cero bases UUID, cero constraints sin validar**, raiz DPAPI coincidente con SHA256 original y los seis archivos originales sin cambios. No quedan destinos temporales creados por este intento.

**Mantenimiento propio presente y API8000 sin listener** tras el fallo. No se arranco API ni se retiraron marcadores manualmente; la condicion de exito para la reapertura no se cumplio. No se ejecutaron los sondeos HTTP de cierre ni se afirma200 live/ready/UI o403 ready;8443 abierto/8445 cerrado fueron comprobados por preflight, sin reiniciar UI ni modificar SSL/AUTH_ORIGIN/Secure. El anterior PG1536/0 fallidas, PG0433/103 omitidas y Angular213/build432.79kB/visual68-142 se conservan; no sustituyen el gate de recovery fallido ni se repiten en este paso.

Los nueve documentos rectores registran el bloqueo real, no el cierre pedido que aun no puede acreditarse. Sin nueva captura visible propia **posterior a la correccion validada y decision explicita**, no hay otro intento administrativo/UUID/recovery ni arranque API; la captura recien consumida esta revocada. El directorio intento-0010-01 es evidencia cerrada de fallo: no sobrescribirlo ni reutilizarlo. F8-F10 cerradas/F11 abierta/F12 bloqueada; sin homologacion por ensayos locales.

### Preparacion De Contingencia F11 Sin Ejecucion (2026-11-26)

El titular autoriza diagnosticar con logs/evidencia existentes y preparar recuperacion sobre head20261126_0010, **sin ejecutarla ni retirar mantenimiento, arrancar API o usar powershell.exe**. Este paso no incluye captura administrativa, conexiones PostgreSQL ni nuevos UUID; la autorizacion/captura del intento anterior esta consumida. F11 sigue abierta/F12 bloqueada/Setup Wizard y empaquetador posteriores a F12.

**Diagnostico y limite de evidencia.** El wrapper anterior solo conservo RuntimeError y suprimio detalle/etapa interna; no hay traceback original recuperable en release.txt/events.jsonl. El log existente cubre17:43:46-52 CST (23:43:46-52Z), con final de actividad del restore, sin ERROR PostgreSQL en esa ventana. Esto favorece una verificacion posterior al restore, pero no identifica exactamente cual. Inspeccion offline de recorded.dump mediante pg_restore --schema-only --file=- confirma el indice parcial uq_f11_provider_name_scope con predicado IN de tres tipos; el comparador anterior solo admitia diferencias textuales para uq_f8_local_kind. **Ese limite del driver es reproducible localmente, pero no demuestra que fuera la causa exacta del fallo original.** No afirmar corrupcion ni homologacion de restore; falta discriminacion real autorizada.

Cambios acotados: tools.f11_release registra inicio/fallo por etapa pg_restore/snapshot_compare/runtime_grants/vault, diferencias de secciones/nombres de indices y codigo de comando/SQLSTATE cuando disponible, nunca filas/SQL/stderr/secretos. Solo admite equivalencia para uq_f8_local_kind y uq_f11_provider_name_scope tras comparar catalogo estructurado y evaluar el predicado sobre el dominio cerrado de seis kind; cualquier otro indice/seccion o semantica distinta aborta. No regex de normalizacion SQL ni migracion aplicada editada. Se agrega tools.f11_recovery y modo tools.f11_local recover; los helpers F1-F10,0001-0010, src, scripts, logos y locks permanecen intactos en este paso.

**Modo preparado, no ejecutado:** exclusivamente release2fa9dc8d-7028-4f24-8000-f468897b0bb4/request93731b27-42a7-4e5f-b3b7-181b6ce4c267, head0010/67 tablas/11 releases/propia validation-running-version1 y nueve tablas nuevas vacias. Revalida identidad local, mantenimiento propio, locks persistentes, ausencia de otras sesiones/API/UUID, espacio, raiz, constraints validadas y evidencia original fijada por SHA256. Seis archivos originales se conservan sin escribirlos; exige que los unicos deltas del artefacto original sean tres herramientas F11 probadas, aprobadas por hash separado. Evidencia nueva en directorio separado, con vinculacion a intento/original y sin falsear su manifiesto historico.

Orden futuro obligatorio: restore real aislado de before0009 **sin upgrade**, proyeccion de preservacion contra0010; restore real aislado del recorded original contra snapshot actual, grants/boveda y manifest nuevo; comprobar origen/artefactos sin cambios; CAS propio version1/running/validation->version2/succeeded/complete/F11_LOCAL_VERIFIED; backup terminal nuevo y restore real aislado, comparacion de todas las filas/esquema salvo campos terminales propios, raiz/catalogos/artefactos/ausencia UUID; solo entonces retirar exclusivamente el mantenimiento propio. La herramienta **no llama Alembic, no reaplica0010, no restaura sobre origen y no arranca ni detiene API**. Finally exterior revoca sellos F8-F11 aun si falla preflight, validacion o subproceso. La futura reanudacion de esta misma fila es contingencia especifica solicitada, no permiso general para reescribir ledger terminal o ignorar la regla general de reintentos de guia05-seccion7.

**Fallo despues del CAS:** puede quedar propia fila succeeded/version2 con mantenimiento conservado y evidencia de fallo terminal; eso no equivale a cierre ni autoriza reabrir. Este modo rechaza filas ya terminales: requiere nueva decision sobre ese checkpoint, nunca devolverlas a running ni repetir la captura automaticamente. Corte/timeout puede impedir limpieza UUID: se conserva mantenimiento y se exige inventario antes de otra operacion, sin borrado automatico de bases ajenas.

Pruebas locales solicitadas: test_f11_local.py **59 aprobadas/3 advertencias conocidas/3.52s**, Ruff focal aprobado. Incluyen comparacion de indices/semantica/NULLS, diagnosticos sin secretos, hashes/deltas, origen/captura/TTL, revocacion finally, CAS, preservacion historica y mantenimiento ante fallos recorded/terminal/escritores/UUID/raiz. Dos pruebas de worker ahora usan tmp_path y no leen el mantenimiento real; guardas runtime intactas. Ninguna prueba local acredita los restores reales pendientes. PG1536/0 fallidas, PG0433/103 omitidas y Angular213/build432.79kB/visual68-142 anteriores se conservan, no se repiten ni se presentan como evidencia de recovery.

Comprobacion actual sin SQL: seis archivos de evidencia original SHA256 intactos,161 archivos en artefacto actual y unicamente tres herramientas con delta; mantenimiento propio presente/sellos F8-F11 ausentes/API8000 sin listener por tabla TCP nativa. **UUID0 es el ultimo conteo SQL posterior al fallo, no una medicion nueva**; no se crearon ni eliminaron destinos en esta preparacion. No nueva afirmacion de salud HTTP, estado SQL o cierre; UI8443 no reiniciada.

Preparacion local lista para solicitar **decision de ejecucion y nueva entrada del titular** en tarea visible `OCOTE F11: credencial administrativa`, DPAPI/contexto F11 propio/TTL60min/sin eco, nunca chat ni renovacion/reutilizacion. No se lanzo la tarea. Antes de ejecutar, revalidar contexto/delta y confirmar que el titular autoriza esos restores UUID y la transicion/reapertura condicional; el diagnostico exacto de la comparacion original sigue pendiente y debe quedar evidenciado, no inferido como probado.

Comando **solo preparado, no ejecutar con esta autorizacion de preparacion**; exige un directorio nuevo y la huella exacta de las herramientas probadas:

```bash
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.f11_local recover \
	--original "$LOCALAPPDATA/OCOTE/f11-final-gates/d9bb0eab-0eec-4831-a681-79eaa500f357/f11-2fa9dc8d-7028-4f24-8000-f468897b0bb4" \
	--artifacts "$LOCALAPPDATA/OCOTE/f11-recovery/intento-0010-01" \
	--approved-tools-sha256 2765708c5a56634b0a9bdcc7713e5f6b8f0d843c4c26d55d0d179f91526773c7
```

Si cambia una herramienta, no recalcular y aceptar silenciosamente la huella: repetir revision/pruebas y registrar nueva decision. No usar final-gates ni el driver source0009 sobre este origen0010.0010 y evidencias originales permanecen inmutables.

### Release F11 Bloqueada Tras Aplicar0010 (2026-11-26)

El titular confirmo una nueva captura sellada y autorizo gates/release condicionada, sin powershell.exe. init-dev --check aprobo PostgreSQL18.4 y preflight(captured=True) verifico API31956/8443 abierto/8445 cerrado; el CLI no admite --captured y ese rechazo de argumentos inicial no descifro ni renovo sello. Consulta ocote_runtime/REPEATABLE READ READ ONLY/ROLLBACK antes del driver confirmo origen0009/58 tablas/10 releases terminales/cero UUID/sin mantenimiento.

Evidencia privada de esta operacion: `LOCALAPPDATA/OCOTE/f11-final-gates/d9bb0eab-0eec-4831-a681-79eaa500f357`. UUID0009->0010/no-op/preservacion/protecciones: **2 aprobadas/4 advertencias/26.99s**. PG1 completo: **536 aprobadas/0 fallidas/12 advertencias/918.73s**. stage-summary registra statuses0/0/1 y release_started=true (duraciones del driver29.656s/923.156s). No se edito el artefacto durante los gates/release; advertencias conocidas sin suprimir.

Con ambos gates verdes, driver verifico/dreno API31956. Intento de release **2fa9dc8d-7028-4f24-8000-f468897b0bb4**, request_id93731b27-42a7-4e5f-b3b7-181b6ce4c267, directorio f11-2fa9dc8d-7028-4f24-8000-f468897b0bb4: f11_started23:43:41.873259Z; equivalencia del indice historico en restore23:43:45.410200Z; backup/restore before con upgrade/boveda verificados23:43:46.853174Z; RuntimeError/f11_failed/maintenance_retained23:43:52.764486Z. Se alcanzo migracion0010/no-op y sus comparaciones de preservacion/grants/boveda antes de insertar el ledger propio. Fallo durante etapa recorded; causa interna exacta no expuesta por el wrapper. No declarar corrupcion, fallo de grants ni una discrepancia concreta sin evidencia.

Archivos conservados: artifact-manifest.json/before-manifest.json/before.dump/events.jsonl/master.dpapi/recorded.dump. before.dump442470 bytes y SHA256 coincidente con manifest; recorded.dump530346 bytes; ambos indices pg_restore --list legibles/codigo0. **Solo before tiene restore verificado**; recorded no tiene manifest de verificacion y terminal no se alcanzo. Un listado legible no sustituye restore ni acredita recuperabilidad completa. No se repitio restore/administracion despues del fallo; raiz DPAPI original y copia privada con SHA256 coincidente, sin mostrar contenido.

Driver revoco F8/F9/F10/F11 en finally; ausencia confirmada por archivos. Consultas posteriores exclusivamente ocote_runtime/READ ONLY/ROLLBACK confirman **head20261126_0010/67 tablas/11 releases:9 succeeded,1 failed historico y1 running**. Propia release0.11.0/source0009/target0010 sigue **phasevalidation/statusrunning/version1/result_codeNULL**; no se falseo estado terminal ni se borro el intento. Nueve tablas nuevas vacias, cero constraints sin validar, cero bases UUID y raiz preservada comprobadas. **Mantenimiento presente y API8000 sin listener** son contencion deliberada, no cierre; no reinicio/sondeos de salud/reapertura ni promesa de200. UI8443 no se reinicio,8445 estaba cerrado en preflight; no nueva afirmacion de salud tras fallo.

**0010 aplicada pasa a inmutable junto con0001-0009.** No volver a ejecutar driver que exige source0009, editar revision/manifiesto, restaurar sobre origen, tocar ledger por SQL manual ni retirar mantenimiento para abrir. Requiere decision explicita del titular sobre contingencia y nueva captura privada visible propia/TTL60min, nunca renovar/reutilizar relevos consumidos. Preparar diagnostico/recuperacion registrada para head0010 e intento running, conservar respaldos y hechos historicos; nuevos cambios de esquema solo revision posterior autorizada. Mantener servicios/escritores detenidos hasta verificacion y reapertura aprobadas segun guia05-seccion7. F11 **no cerrada**; no completar por documentos ni PG1 verde.

Los nueve documentos rectores registran este bloqueo real, no el cierre solicitado que no pudo acreditarse. PG0433/103 omitidas/Ruff/pip y Angular213/build432.79kB/visual68-142 anteriores conservados; no se repiten por tarea documental. F8/F9/F10 permanecen cerradas, F12 bloqueada y Setup Wizard/empaquetador in-house posteriores a F12; sin homologacion cliente/proveedor/ClamAV/custodia por ensayos locales. Los estados inferiores de0010 sin aplicar, source0009 actual, cero mantenimiento y API activa son historicos en lo sustituido por esta acta.

El2026-11-26 el titular autoriza F11: SSO OIDC/SAML/LDAP, trazabilidad GitHub/GitLab, API keys con scopes acotados y webhooks salientes firmados con secretos en boveda. F8/F9/F10 permanecen cerradas; origen conocido20261126_0009/58 tablas/10 releases. F12 bloqueada, Setup Wizard/empaquetador in-house diferidos al cierre final posterior a F12. Esta autorizacion sustituye solo bloqueos F11 historicos; no incluye Bitbucket ni sincronizacion CalDAV/Outlook/Google, ni renueva D06/D07.

Contrato en SDD e incremento arquitectonico registrados antes de codigo: RN-10/RN-11/RN-12/D10/D11/D12/D13/D15, flags fail-closed/apagados hasta Modulos, configuracion tipada/alcance servidor/reautenticacion/version409/auditoria, secretos AES-256-GCM write-only y pruebas vivas solo contra identidad/destinos aprobados. Prueba no activa y activacion exige revision vigente probada hace<=10min. No auto-link por email/JIT privilegiado ni tokens IdP en SPA; acceso local de emergencia y revocacion son gates, no configuracion inventada.

0010 futura aditiva desde0009, nuevas tablas de integraciones/identidades/keys/vinculos/entregas y correlacion/replay SSO, lista/conteo final antes del DDL. Preservar integramente las58 tablas/datos/historia/raiz/grants; cero seeds/defaults.0001..0009/helpers anteriores/scripts/public/logos/package-lock.json/backend/requirements.lock protegidos. Herramientas F11 propias, sin reutilizar relevos ni editar helpers anteriores.

**Bloqueo inicial comprobado, F11 no implementada ni migrada:** metadatos de entorno Python muestran PyJWT2.15.1, cryptography50.0.2 y httpx0.28.1; Authlib, python3-saml, PySAML2, signxml, lxml, ldap3 y python-ldap ausentes. SDD/RN-12 exige librerias mantenidas; la orden protege el lock Python. Se requiere decision expresa sobre excepcion acotada para dependencias SSO antes de implementarlas; no instalar paquetes sin fijacion/hashes, tocar locks protegidos o construir XMLDSig/LDAP manual. No nuevas conexiones PG/pruebas de negocio/proveedores, capturas, UUID, DDL, PG1, release ni reinicios F11 ejecutados. Estado heredado F10 no equivale a nueva medicion runtime F11.

Gates pendientes actualizados: compatibilidad de workers anteriores sobre0010 sin editar helpers historicos, herramientas F11 de gates/release y escenarios PG propios; mantener flags no habilitables hasta completar. UI21/PG0/Ruff/pip/Angular completa/build y visual aislado1280/360 CSS aprobados con limites arriba; repetir si cambia codigo relevante,8445 cerrado obligatorio. Captura administrativa/UUID/PG1/release siguen bloqueados y no autorizados en este paso focal. Solo despues de todos los gates y nueva autorizacion de operacion, tarea visible `OCOTE F11: credencial administrativa`, DPAPI/contexto F11 propio/TTL60min, entrada sin eco fuera del chat. Driver F11 debe ejecutar ensayo UUID0009->0010/no-op/protecciones, PG1 completo, solo si100% drenaje nativo verificado/release guia05-seccion7 y revocacion finally F8/F9/F10/F11. Nunca renovacion silenciosa ni captura temprana mientras falten gates. Al terminar esa futura operacion API127.0.0.1:8000 sin PGPASSWORD/live/ready200 y ready403 sin token, Angular21/F11 https://localhost:8443/proxy200/recursos reales y8445 cerrado, SSL/AUTH_ORIGIN/Secure intactos. No cerrar F11 ni homologar proveedores por mocks.
