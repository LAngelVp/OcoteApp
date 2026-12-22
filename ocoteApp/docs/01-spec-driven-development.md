# OCOTE: especificacion funcional y visual

### Detalle Enriquecido De Subtareas0017 (2026-12-21)

En `/tareas/:id`, la descripcion de tarea se lee a todo el ancho antes de Subtareas.
El ojo de cada fila abre una consulta sin escritura para cualquier lector autorizado,
incluso tras el cierre. Muestra estado, puntualidad, fechas, version y pasos propios;
no confundir las instrucciones con evidencia de archivo ni con una accion de completar.

`SubtaskCreate` y `SubtaskUpdate` reutilizan el tipo de `tasks.description`: texto
literal o documento `OCOTE_RICH_V1` validado, hasta 10000 caracteres incluido formato.
El visor no interpreta HTML. El alta sin detalle usa `''`; en PATCH omitir el campo
lo preserva, enviarlo vacio lo borra. Las lecturas de lista y detalle devuelven el campo.
Admin y lider pueden editar dentro del alcance; colaborador puede escribir pasos al
crear bajo su tarea asignada, no modificarlos despues. Gerente solo consulta estos datos.
El modal permite editar solo en estado editable; se conservan ambos expected_version,
historial, auditoria y el borrador ante409. [Acta59](03-estado-actual-y-roadmap.md#59-detalle-enriquecido-de-subtareas0017-2026-12-21).

### Evidencia Por Tarea0016 (2026-12-21)

[Acta58](03-estado-actual-y-roadmap.md#58-evidencia-obligatoria-por-tarea0016-2026-12-21)
registra el incremento autorizado, sin reabrir RF/RN/D/F ni reescribir0015 o anteriores.
tasks.requires_evidence es booleano no nulo, false por defecto. Las tareas anteriores
quedan false; no se cambia su version, fechas, etapa, historial ni auditoria existente.
No se cambia automaticamente la configuracion de etapas ni la politica de archivos.

La exigencia efectiva al mover es stage.requires_evidence OR
(task.requires_evidence AND stage.kind="completed"). El kind tecnico decide el cierre,
no el nombre visible de la etapa. Debe seleccionarse al menos una evidencia disponible
y verificada de la misma tarea; se conserva la comprobacion de integridad y anulacion.

| Etapa exige | Tarea exige | Destino | Evidencia obligatoria |
| --- | --- | --- | --- |
| false | false | completed | No |
| false | true | completed | Si |
| false | true | open o blocked | No |
| true | Cualquier valor | Cualquier etapa | Si |

Solo admin y lider dentro de su departamento pueden establecer/editar el flag.
colaborador/gerente no pueden modificarlo, tampoco enviando false; no se admiten
ediciones de tareas completadas/anuladas. Crear acepta booleano estricto/default false;
editar usa expected_version, y omitir el campo conserva su valor. Cambios a false/true
quedan en task_history task_updated y audit_events administration_changed, con antes/
despues y version, en la transaccion del comando; el alta registra task_created.
Detalle/listados/Kanban lo exponen mediante la lectura existente del estado de tarea.

Crear/Editar agrega "Requiere evidencia para completar" solo en formularios de gestion
autorizados, con ayuda; detalle/Kanban muestran indicador. El modal usa la misma regla
efectiva, seleccion obligatoria y avisos de ausencia/cargas deshabilitadas, sin bypass.
El Administrador puede desmarcar la exigencia global de Completado en Etapas y marcar
solo tareas de entregables formales. Una etapa que siga exigiendo evidencia prevalece.
0016/PG1 real pendientes de aplicacion/ensayo; no nueva instalacion por gates locales.

### Catalogo Ampliado De Evidencias0015 (2026-12-21)

[Acta57](03-estado-actual-y-roadmap.md#57-catalogo-ampliado-de-evidencias0015-2026-12-21)
registra decision explicita: la lista solicitada suma21 codigos, todos conservados;
0014 ya versionada en de174a2 permanece inmutable y se crea0015 posterior. Sustituye
solo el catalogo vigente de ocho tipos descrito abajo, no su evidencia historica.
Base pdf/png/jpeg, techo10 MiB, permisos, escaneo y auditoria permanecen iguales.

| Categoria | Codigos curados |
| --- | --- |
| Imagenes | png, jpeg, webp, gif, tiff (.tif/.tiff) |
| Ofimatica sin macros | docx, xlsx, pptx, odt, ods, odp |
| Documentacion | pdf, txt, md, rtf, log |
| Datos | csv, tsv, json, yaml (.yaml/.yml), xml |

Todos son opciones cerradas, nunca MIME/extensiones libres. Prohibidos doc/xls/ppt,
formatos con macros, ejecutables/scripts, HTML/SVG y ZIP/RAR/7z genericos. Al menos
un codigo unico activo. UI ordena/etiqueta por categoria tanto politica como S3/Azure.
MIME nuevos canonicos: image/webp, image/gif, image/tiff; application/vnd.oasis.opendocument.
text/spreadsheet/presentation; text/markdown, application/rtf, text/x-log,
text/tab-separated-values, application/json, application/yaml y application/xml.

WebP/GIF/TIFF clasico: firma real, Pillow verify/load, dimensiones<=4096 por eje,
<=16777216 pixeles por cuadro,<=100 cuadros y<=33554432 pixeles acumulados; avisos
de corrupcion/decompression bomb fallan cerrado. ODF comparte guardas ZIP de OOXML,
exige mimetype exacto primero/sin comprimir, content.xml y META-INF/manifest.xml,
body y tipo de manifiesto coincidentes. Rechaza Basic/Scripts, referencias activas,
scripts inline y MIME de macros/scripts incluso con un payload renombrado .bin.

MD/LOG/TSV/YAML/JSON/XML/RTF requieren UTF-8 sin NUL. JSON exige sintaxis valida y
sin constantes no finitas; XML usa defusedxml sin DTD ni entidades externas. RTF
exige encabezado/cierre y rechaza object/objdata/filetbl/htmltag; no es un procesador
RTF completo. YAML solo valida texto UTF-8, no ejecuta ni interpreta etiquetas.
Browser MIME vacio/text/plain/octet-stream no sustituye contenido; se guarda el
MIME canonico. Todas las descargas, local/remota, son attachment con nosniff;
Markdown/XML/JSON nunca se renderizan como HTML por OCOTE.

0015 solo amplia CHECK; no agrega defaults ni reescribe configuracion/evidencias.
0014 conserva inicializacion pdf/png/jpeg. PG1 real0014->0015 preparado/no ejecutado;
gates offline no homologan motores, cliente ni una migracion aplicada.

### Politica Curada De Evidencias0014 (2026-12-21)

[Acta56](03-estado-actual-y-roadmap.md#56-politica-curada-de-evidencias0014-2026-12-21)
autoriza0014 despues de0013, sin alterar RF/RN/D/F, revisiones historicas, evidencias
o configuraciones anteriores. Base nueva evidence_allowed_types=[pdf,png,jpeg];
no sobrescribe evidence_max_bytes. Catalogo cerrado: PDF/PNG/JPEG, DOCX/XLSX/PPTX
sin macros y CSV/TXT UTF-8. Extension/MIME arbitrarios no son configurables; al menos
un codigo unico activo. Ejecutables/scripts/SVG/HTML/ZIP genericos y macros prohibidos.

Administracion -> Configuracion -> Politica de evidencias edita tipos y el mismo
evidence_max_bytes de Parametros, con contrasena actual, motivo y ambas versiones.
Servidor audita ambos ajustes en una transaccion;409 conserva/bloquea hasta descarte.
Techo10485760 bytes=10 MiB=10.48576 MB. Se muestran bytes/MiB/MB, sin otro ajuste global.
S3/Azure conservan limites propios y seleccion curada; tipos efectivos son interseccion
con politica global, tamano efectivo=min(techo,global,destino). Interseccion vacia cierra cargas.

PDF/PNG/JPEG conservan sus firmas actuales. OOXML exige ZIP con firma, hasta1024
entradas/64 MiB totales/32 MiB por entrada/expansion100:1, sin traversal, enlaces,
entradas duplicadas, cifrado ni contenido activo/embebido. Comprueba Content_Types,
relaciones y parte principal word/xl/ppt con namespaces exactos; rechaza vbaProject,
tipos macroEnabled, ActiveX y formatos activos. Relaciones de macros/objetos activos
se rechazan incluso con binarios renombrados. TXT/CSV exige UTF-8 sin NUL.
MIME del navegador no decide formatos nuevos: se deriva canonico del contenido y
extension curada. Proveedor activo obligatorio; StructuralOnly sigue siendo decision
auditada sin antivirus, nunca fallback automatico ante error.

GET /tasks/{id}/evidence agrega allowed_types/allowed_extensions/accept y limite
efectivo. Detalle, dialogo y transicion usan esos metadatos; sin politica valida no
habilitan carga, y recargar descarta un archivo fuera de la politica vigente.
Cambiar politica no retira ni reescanea originales historicos.0014 no aplicada en
esta pasada; PG0 no sustituye la certificacion PG1 real ni homologacion de proveedores.

### Anulacion Canonica0013 Y Subtareas Del Colaborador (2026-12-21)

Contrato autorizado [acta53](03-estado-actual-y-roadmap.md#53-anulacion-canonica0013-y-subtareas-propias-2026-12-21),
sin renumerar RF/RN/D/F. Codigo head20261221_0013, down_revision20261130_0012;
no aplicada al origen ni validada con SQL real en esta pasada. Sustituye la parada
documental de acta52 solo en el alcance expresamente autorizado.

Planes, objetivos, tareas y subtareas incorporan cancelled_at/cancelled_by/cancel_reason.
Los tres campos son nulos o una anulacion completa con motivo de10..2000 caracteres,
actor y timestamp. No se modifica status ni se concede DELETE. Originales, trabajo
completado, anulaciones terminales, historia y evaluaciones finales siguen inmutables.

| Recurso | Permiso para anular | Guardas |
| --- | --- | --- |
| Plan | admin/gerente |409 con objetivos no anulados, plan cerrado o cualquier evaluacion vinculada. |
| Objetivo | admin/gerente |409 con tareas no anuladas, padre cerrado/anulado o evaluacion del mismo plan/departamento. department_id cambia solo sin ninguna tarea, incluidas anuladas; annual_plan_id no cambia. |
| Tarea | admin/lider del departamento |409 completada, padre cerrado/anulado o item de evaluacion final; gerente/colaborador403. |
| Subtarea | admin/lider del departamento y colaborador en tarea propia |409 completada, padre cerrado/anulado/evaluado o version distinta. Colaborador sobre tarea de tercero403. |

Colaborador puede crear, completar y anular subtareas pendientes en sus tareas
asignadas abiertas. No adquiere permiso para crear/editar/anular planes, objetivos o
tareas, reasignar ni cambiar compromiso. La edicion de subtarea sigue admin/lider;
el compromiso vigente, admin/gerente. No se cambian datos de apertura de impedimentos.

POST /api/v1/{annual-plans|objectives|tasks|subtasks}/{id}/cancellation exige motivo y
expected_version; subtarea tambien expected_task_version. Guarda anulacion/version,
audit_events y task_cancelled/subtask_cancelled en una transaccion. SQL exige auditoria
e historial diferidos, sin UPDATE/DELETE de historia ni cascadas destructivas.

Consultas activas excluyen anulados y sus ancestros: listas, selectores, Timeline,
Kanban, busqueda y Analitica. RN-03 excluye subtareas anuladas de todo COUNT, tambien
pending_closure;1/3=33.33% pasa a1/2=50% al anular una pendiente. Finales conservan
sus snapshots. Anular una tarea retira solo su item de borradores vinculados y recompone
metricas/version con auditoria, sin regenerar otros snapshots ni ampliar permisos de
recalculo del Lider. Anular subtarea evaluada queda bloqueado.

Angular ofrece Editar/Eliminar en filas y Detalle, motivo/confirmacion explicita y
conservacion409 hasta descarte/recarga. Departamento del objetivo muestra bloqueo
explicativo si hay tareas historicas. Desactivar/Archivar secundarios reutiliza
comandos existentes y reautenticacion donde aplica, nunca purga versiones o ejecuciones.
Validacion visual completa1280/360 y AA pendiente por decision expresa del titular;
las pruebas de codigo no sustituyen esa comprobacion.

### Descripcion Enriquecida Y Evidencias De Tareas (2026-12-21)

Incremento [acta51](03-estado-actual-y-roadmap.md#51-evidencias-y-descripcion-enriquecida-de-tareas-2026-12-21),
sin renumerar RF/RN/D/F ni cambiar permisos, finales o revisiones aplicadas.
Descripcion admite texto plano heredado o documento versionado OCOTE_RICH_V1:
parrafos, encabezados, listas, negrita, cursiva y enlaces HTTPS sin credenciales.
El limite existente de10000 caracteres incluye serializacion; maximo200 bloques y500
segmentos. Editor con API nativa, pegado como texto y render estructurado; nunca HTML
ejecutable, innerHTML, atributos libres ni URLs javascript/data. Servidor valida el
documento antes de persistir; objetivos conservan su contrato de texto plano.

Evidencias mantienen almacenamiento privado y validador unico configurado. Kanban,
Detalle y transicion usan pagina5 y next_cursor. Completar requiere IDs activos de la
misma tarea; la carga dentro del dialogo devuelve la nueva version para el comando.
Modificar anota o reemplaza mediante nuevo archivo escaneado. Eliminar anula con
motivo, sin DELETE ni alterar originales; anuladas dejan de estar disponibles para
lectura activa, descarga o transicion. Anotacion, anulacion y reemplazo requieren rol
y alcance servidor, tarea abierta, expected_version de tarea y motivo, con historia,
auditoria e incremento de version en la misma transaccion.409 conserva y bloquea
reenvio hasta descarte/recarga. No se modifica una tarea cerrada ni un corte final.

### Alcance Vigente Y Lectura Del Documento (2026-12-01)

Esta especificacion conserva las reglas de negocio y su historia. Para el entorno y la entrega actuales prevalecen [acta33](03-estado-actual-y-roadmap.md#33-migracion-controlada-a-python31312-2026-12-01), [entrega17](05-paquetizacion-instalacion-y-actualizaciones.md#17-entrega-vigente-con-python31312-2026-12-01) y [AGENTS](../AGENTS.md). Las referencias312 y los pendientes de puntos ya completados en actas anteriores son antecedentes, no ordenes actuales. No se renumeran RF/RN/D/F ni se reabren fases por esta alineacion documental.

- **Producto:** misma aplicacion Angular21/backend Python3.13.12 x64 para Web y escritorio; PostgreSQL18. El servidor sigue comprobando rol y alcance, fechas originales, historia y evaluaciones finales. No ranking de personas ni precarga de datos de negocio.
- **Funciones:** Puntos1/2/3/4 y orientacion de formularios implementados. Evidencias privadas, cierre visible, bootstrap offline y nombres espanoles no amplian permisos. UUID/codigos/versiones siguen siendo las referencias de comandos; nombres faltantes solo mediante lecturas aditivas ya autorizadas, nunca identidades inventadas.
- **Modulos:**29 interruptores incluidos en MODULES, cero FUTURE_MODULES en el catalogo actual. Incluido no significa activo o proveedor homologado; ausencia/apagado/configuracion incompleta bloquean. Planes/tareas/branding/evidencias no se convierten en flags nuevos. Mantener Guardar->Probar->Activar y validador unico, sin fallback ante fallo antivirus.
- **Instalacion:** Python3.13.12 y verificador confiable antes de autenticar Web; desktop incluye runtime/Tk/dependencias aprobados. Firma/target se verifican antes de extraer. Estado nuevo abre Wizard con codigo temporal y primer Administrador humanos; estado sellado abre runtime y parcial/mantenimiento bloquea sin reinicializar. Confianza local solo del usuario Windows y con consentimiento; no bypass HTTPS.
- **Entrega:** cinco archivos Web en version/web y EXE/huella en version/desktop, con version nueva y ancla independiente. Insumos313 ya preparados para piloto, no aprobacion comercial. Copias312 antiguas no se actualizan ni se renombran como313. Paso de un cliente312 a313 requiere plan/pruebas propios.
- **Limites:** codigo head0012/doce revisiones, ultimo origen documentado0011/72 tablas/12 releases; no medicion nueva ni aplicacion0012 por estos documentos. Pruebas locales863/109 omitidas/13 advertencias no acreditan PG1, antivirus/proveedores reales o cliente limpio. ZIP313 firmado, EXE y piloto/recuperacion/aprobacion operativa siguen pendientes; excepciones no renovadas.

La [guia de uso](../MANUAL-MAESTRO-OCOTE.md) presenta recorridos para proveedor, administrador y relevo en lenguaje sencillo; esta especificacion sigue gobernando comportamiento y aceptacion.

### Instalacion Desktop Offline Autorizada (2026-12-01)

[Contrato16](05-paquetizacion-instalacion-y-actualizaciones.md#16-instalador-desktop-autosuficiente-y-offline-2026-12-01)/[acta31](03-estado-actual-y-roadmap.md#31-bootstrap-e-instalador-desktop-offline-2026-12-01) amplian exclusivamente el canal escritorio: instalador en espanol con Python3.12/Tk/dependencias offline aprobadas, bootstrap de confianza y rutas/TLS privados automaticos. Reemplaza el requisito historico de Python/estado sellado previos solo para esta entrega nueva: estado inexistente abre el mismo Wizard en /instalacion; emparejamiento temporal, captura humana del primer Administrador, aprobacion y sellado irreversible permanecen obligatorios. Estado sellado abre runtime; estado parcial/mantenimiento no se reinicializa. CA distinta del servidor con SANlocalhost y confianza CurrentUser solo consentida, nunca bypass TLS/LocalMachine automatico. No RF/RN nuevos ni cambios generales de textos/IDs del Punto4, roles/sesion/negocio. PG0/simulaciones no acreditan nuevo EXE ni instalacion cliente; los insumos offline aprobados siguen pendientes.

### Canal De Escritorio Windows (2026-11-30)

[Acta29](03-estado-actual-y-roadmap.md#29-escritorio-windows-aditivo-2026-11-30)/[uso desktop](../desktop/README.md). Canal aditivo, no fases/RF/RN nuevos ni copia de logica funcional. La ventana App consume el mismo Angular/backend del paquete firmado: permisos, fechas, sesiones/CSRF/Web Locks, evidencia, configuracion y auditoria siguen siendo los del servidor. Remote conecta solo HTTPS aprobado; Local necesita instalacion sellada previa, no instala ni migra al hacer doble clic. Splash/error/configuracion nativos sin consola; perfil de navegador separado e instancia unica por usuario. El cierre solo administra los procesos iniciados por desktop y no apaga un servicio ya existente. Reapertura/actualizaciones permanecen en el protocolo de entrega, sin auto-update desde Git ni bypass TLS. No se agrega PWA/offline; no se promete certificacion de accesibilidad/GUI/instalador por pruebas unitarias simuladas.

### Validacion De Archivos Con Proveedor Explicito (2026-11-30)

[Contrato13](05-paquetizacion-instalacion-y-actualizaciones.md#13-validacion-de-archivos-y-revision0012-2026-11-30)/[acta28](03-estado-actual-y-roadmap.md#28-validacion-de-archivos-y-revision0012-2026-11-30) actualizan la eleccion de escaneo sin alterar roles, alcance, formulas ni hechos historicos. Tres modos oficiales, seleccion/activacion solo admin: windows_defender recomendado en Windows, clamav o structural_only. Guardar invalida prueba/activacion; Probar debe aprobar misma revision y Activar exige prueba fresca. Un unico validador activo, sustitucion auditada. StructuralOnly no es antivirus: pide contrasena actual, motivo de10..1000 caracteres y riesgo aceptado expreso al activarlo; evidencia inmutable de actor/instante/revision/aceptacion sin password. Defender/ClamAV fallidos siempre bloquean, nunca pasan a formato. Evidencias conservan extension/MIME/firma/limite BD; logos recodificados/verificados y CSV/XLSX conservan parsers/limites propios. UI y API distinguen Verificada con antivirus (proveedor) de Validada solo en formato (sin antivirus). Nueva0012 necesaria por CHECKs,0001-0011 intactas, sin datos predeterminados ni reactivacion de fases. Validacion actual PG0/Angular/build, no aceptacion productiva o motor real.

### PostgreSQL Portable Local Integrado (2026-11-27)

[Contrato12](05-paquetizacion-instalacion-y-actualizaciones.md#12-postgresql-portable-integrado-2026-11-27)/[acta27](03-estado-actual-y-roadmap.md#27-postgresql-portable-local-integrado-2026-11-27). Incremento de instalacion, sin RF/RN nuevos ni reabrir F1-F12. Local permite preparar PostgreSQL18 portable solo en directorio nuevo bajo estado privado fuera del checkout: puerto entero libre1..65535, base ocoteAppDatabase readonly/Literal y tres passwords distintas de14..128 caracteres/3 clases/sin controles. Host local fijado127.0.0.1; no instalacion manual previa ni host/IP/CA en ese formulario. Externo/Nube conserva roles/destino aprobados/verify-full/CA y aprovisionamiento DBA. Accion Preparar e instalar une cluster nuevo con0011/no-op/admin explicito/DPAPI/sellado irreversible; no defaults de negocio. Carpeta existente no vacia/PID ajeno/puerto ocupado/version incorrecta/estado parcial bloquean sin reset ni borrado; fallo detiene solo proceso propio validado y retiene evidencia. Contratos de sesion/CSRF/origen/TLS/roles/alcance intactos. PG0/Angular/build aprobados, no SQL real ni homologacion portable cliente por mocks.

### Etapa2 Release Engineering: Contrato Validado Localmente (2026-11-27)

[Acta26](03-estado-actual-y-roadmap.md#26-etapa2-release-engineering-2026-11-27)/[runbook11](05-paquetizacion-instalacion-y-actualizaciones.md#11-etapa2-release-engineering-2026-11-27). No RF/RN nuevos ni fases funcionales reabiertas, tablas o migraciones adicionales. Firma Ed25519 separada sobre ZIP exacto+manifest canonico, verificacion exige clave publica independiente y rechaza alteracion/clave incorrecta; keygen solo directorio nuevo/ACL privada/fuera del repo. SBOM CycloneDX1.6 determinista obligatorio/1034 componentes con versiones/hashes de ambos locks (runtime y build), cubierto por manifest/firma; no certificacion de ausencia de vulnerabilidades. Auditoria npm21 moderadas/Python2 avisos unicos setuptools (1 moderado/1 bajo), sin tocar locks o renovar excepciones2026-12-24. Reopen explicito/noSQL requiere identidad sellada/recibo HMAC/marker+backup verificado/artefacto firmado/healthTLS200 del runtime esperado, discrepancia conserva mantenimiento. Metadata de salud solo ready200 autenticado del lanzador distribuible; negocio cercado por marker en estado privado. Cuenta operativa/custodia/servicios/destinos se aprueban en Etapa3; plantillas no crean usuarios, catalogos o configuracion de negocio. PG0715/108 omitidas/Ruff/pip/simulaciones no sustituyen piloto, ClamAV/conectores reales/AA integral/E2E cliente. Baseline de servicios en esta etapa sin listeners, no salud nueva sobre origen; F7 anterior conserva su evidencia802/802.

**Estado vigente: bloque final F7 cerrado local/sintetico, asistente y distribucion (2026-11-27).** [Acta final](03-estado-actual-y-roadmap.md#cierre-local-del-bloque-final-f7-setup-y-distribucion-2026-11-27) sustituye pendientes historicos inferiores sin renumerar RF/RN ni alterar contratos. UUID empaquetado1/1/0 omitidas/51.09s y PG1 completo802/0 fallidas/0 omitidas/1117.23s acreditan localmente conexion/roles/grants,0011/no-op/admin Argon2id/auditoria, codigo de un uso/DPAPI/sellado irreversible/bloqueo posterior/estado no reabrible, upgrade con backup cifrado/restore autenticado y preservacion raiz-bootstrap-historia. Paquete/huella69653b18 sin cambios durante gates, prueba repetida dentro de PG1; interfaz Angular230/Architect434.15kB/visual18-14-143 previos intactos. Origen ya sellado0011/72/12 intacto READ ONLY, UUID0/sellos0/mantenimiento ausente; salud200/200/403 directa-proxy/TLS/8445 cerrado y servicios sin reinicio. Modulos/custodia/configuracion funcional siguen explicitos/sin seeds/fail-closed. No sustituir validacion cliente/ClamAV/conectores/proveedores/custodia/off-host/firma por gates locales, ni prometer AA completa/E2E integrado por capturas sinteticas.0001-0011 y evidencias inmutables; mas administracion requiere nueva autorizacion/captura propia, sin reutilizar relevos.

**F7 final: evidencia UUID positiva, PG1 sin resultado final y no cierre contractual (2026-11-27).** [Acta revision03](03-estado-actual-y-roadmap.md#f7-final-uuid-aprobado-pg1-interrumpido-por-timeout-y-revision03-2026-11-27): UUID empaquetado1/1/sin omitidas/50.72s acredita tecnicamente setup0011/no-op/emparejamiento consumible/admin/sellado/bloqueo posterior y update cifrado/restore/preservacion; PG1 corto por limite de ejecucion1200s, no es una aprobacion ni un fallo funcional demostrado de todos los RF. Sin cambios de contrato RF/RN/roles/alcance/TLS/limites de negocio. Correccion local de orquestacion mantiene TTL administrativo60min sin renovacion, presupuesto restante con180s para limpieza, logs completos privados y termina solo procesos hijos del gate. Limpieza requiere captura nueva, UUID exacta/cluster/owner/sin sesiones, sin FORCE/origen. Una UUID residual pendiente, origen0011/72/12 preservado con hashes completos/seguridad READ ONLY. Nueva huella69653b18/revision03/PG0694/108 omitidas/Ruff/pip no sustituyen PG1 real; esperar confirmacion/captura para limpieza acotada y reensayo. No cierre final ni homologacion real por evidencia parcial.

**Estado F7 final tras Corte2 bloqueado (2026-11-27), sin cierre contractual.** [Acta25 vigente](03-estado-actual-y-roadmap.md#f7-final-corte2-bloqueado-en-boveda-y-correcciones-locales-2026-11-27): instalacion0011/no-op/admin/sellado alcanzo sus asserts reales en UUID, upgrade fallo antes de respaldo por referencia a version inexistente de secretos; PG1 no ejecutado y sellos revocados. Columna corregida a secret_version y errores de etapas ya no se presentan falsamente como conexion caida;503 real sigue sanitizado. Sin cambios RF/RN/permisos/limites/guardas o0011. Ensayo futuro debe ejecutar backend del paquete extraido, comprobar codigo inicial de un uso/bloqueo despues de sellar/reinstalacion denegada/sin credencial administrativa en runtime y restore desde backup cifrado autenticado, no desde original plano. Contratos sin rebaja;40 focales/PG0686/108 omitidas/Ruff/pip son evidencia local, no nueva aprobacion PG real. Nueva huella7e53bbd8/revision-02 y captura visible propia antes de repetir UUID/PG1; eb97/revision-01 historicos. Origen sellado0011/72/12 preservado con hashes completos/READ ONLY/UUID0/sellos0; no homologacion por corregir fixture o compilar.

### Contrato Del Bloque Final F7 Corte1 (2026-11-26)

[Acta25](03-estado-actual-y-roadmap.md#25-bloque-final-f7-corte1-2026-11-26)/[guia05 contrato10](05-paquetizacion-instalacion-y-actualizaciones.md#10-bloque-final-f7-asistente-y-distribucion-2026-11-26) autorizan Setup Wizard web y empaquetador/actualizador in-house tras F1-F12. No RF/RN nuevos ni renumeracion, tablas o revisiones adicionales:0001-0011 inmutables,72 tablas existentes. **ocoteAppDatabase local ya esta sellada/12 releases terminales; nunca es destino nuevo.** Corte1 implementado/validado sin PostgreSQL/PG1/UUID/captura/reinicios8000-8443, no homologacion real ni cierre final F7.

Asistente en /instalacion, solo proceso instalado explicitamente en estado SO nuevo. GET /api/v1/setup/status requiere capacidad/origen o Referer exacto de GET; POST /setup/pair consume codigo de un uso y entrega capacidad de sesion solo memoria sin renovar15min. POST /setup/connection-tests exige emparejamiento/ambos roles/host-IP aprobada/PG18-UTF8/base exacta/btree_gist/grants y readonly antes de persistir credenciales; externo verify-full/CA/hostname y DNS fijado, identidad interna coincidente entre roles incluso tras NAT. POST /setup/install requiere test_id vigente10min/huella completa de campos y admin explicito/razon/zona IANA; revalida destino vacio bajo lock, checkpoint durable y migracion0011/no-op comparado/72 tablas/constraints/grants. Admin Argon2id/sin defaults ni catalogos/instancia-raiz DPAPI256/RSA3072/CSRF/origen HTTPS y cierre irreversible/ledger propio. Instancia/configuracion/sello/esquema/usuarios existentes403/409; inaccesibilidad503, nunca virgen. API normal siempre403; fallo parcial409 SETUP_RECOVERY_REQUIRED, sin reset publico.

Vista Material21/logos/tokens OCOTE/radios8px, secretos write-only/en memoria/NO_SESSION, errores problem+json/request_id, codigo inicial consumible/limpieza al salir y redireccion /login solo al sellar o encontrar instancia sellada. Cambio de conexion invalida prueba; backend no confia en el indice del stepper. Pruebas230 Angular/6 de setup con DOM vertical, visual18 capturas1280/360 CSS/143 muestras activas AA, sin homologacion WCAG completa por esa muestra. Paquete SHA256 determinista y verificador de todo payload; excluye secretos/datos/logs/ensayos, incorpora licencias. Update nunca crea otro admin/raiz ni pisa configuracion/datos/historia; seccion7 de guia05/restore UUID previo obligatorio. Huella tecnicaeb97bb06/230 archivos y nueve documentos por hashes separados; ensayos PostgreSQL reales solo Corte2 con nueva decision/captura propia.

**Estado contractual vigente: F12 cerrada local/sintetico (2026-11-26).** [Acta24 de cierre](03-estado-actual-y-roadmap.md#cierre-f12-tras-release0011-2026-11-26) sustituye las esperas/proyecciones historicas de Corte1/Corte2 siguientes: UUID4 y PG1 completo753 aprobadas/0 fallidas acreditan RF-34/RF-35/RN-19/RN-20 localmente bajo huella aprobada5c79247d, sin relajar roles/alcance/SQL NULL/guardas/auditoria/limites. Release0011 complete/succeeded/version2/F12_LOCAL_VERIFIED,72 tablas/12 terminales,67 anteriores preservadas/cinco nuevas vacias; tres backups/restores reales/grants/boveda/preservacion aprobados/cero UUID/sellos/mantenimiento. API/UI F12 actualizadas en8000/8443, salud200/200/403/main-rutas-lazy-proxy200/TLS estricto con certificado identico/8445 cerrado. Flags nuevos siguen fail-closed/sin seeds y requieren activacion explicita en Modulos; no homologacion AV/proveedores/agente/custodia/cliente ni E2E por confianza pendiente del autofirmado en navegador integrado.0001-0011 inmutables/no repetir administracion sin nueva autorizacion/captura; F8-F12 cerradas localmente, Wizard/empaquetador final post-F12 separado y aun no autorizado.

### Contrato F12 Corte 1 Autorizado (2026-11-26)

**Corte2 bloqueado en JSONB/correccion local validada, sin cierre.** [Acta24](03-estado-actual-y-roadmap.md#f12-corte2-bloqueado-en-jsonb-y-correccion-integral-local-2026-11-26): migracion/preservacion/grants y auditoria/guardas aprobaron en UUID, dos flujos import fallaron409 por JSON null en columna que exige SQL NULL. Binding corregido en modelos, constraints intactos y semantica SQL NULL/JSON null comprobada READ ONLY. Alcance de staging endurecido ante rol lider, sin cambios de permisos reales;70 focales/PG0646/107 omitidas/Ruff/pip aprobados. Nueva huella con tests5c79247d/manifiesto en acta, esperar captura visible/confirmacion antes de repetir gate; PG1/release0011 no iniciados/origen0010 intacto/F12 abierta/Wizard-empaquetador post-F12.

**Corte2 bloqueado en fixture, no cierre contractual.** [Acta24](03-estado-actual-y-roadmap.md#f12-corte2-bloqueado-en-fixture-y-corregido-localmente-2026-11-26): migracion UUID/no-op/preservacion/grants aprobo, otros3 casos fallaron en setup405 antes del cuerpo; no PG1/release/origen0011. Tests corregidos al contrato PUT de politica/flags y versiones actuales, PG0640/107 omitidas/Ruff/pip aprobados; codigo productivo/roles/reautenticacion/validaciones no cambiados. Origen0010/67/11 terminales/cero UUID/sellos, sin mantenimiento/reinicios. Nueva captura visible/confirmacion antes de repetir gate completo; F12 abierta/Wizard-empaquetador post-F12.

**Corte2 autorizado/preflight detenido; recuperacion puntual de PG completada, nueva captura necesaria.** [Acta24](03-estado-actual-y-roadmap.md#f12-preflight-de-corte2-y-recuperacion-puntual-pid27420-2026-11-26): no UUID/PG1/release ni cambio contractual/codigo tras Corte1. PID27420 retirado solo tras autorizacion especifica/backup privado/doble Win32-TCP/hash estable; PostgreSQL recuperado y origen0010/67 tablas/11 terminales verificado READ ONLY, cero UUID/tablas F12/sellos. No cierre/homologacion por recuperar disponibilidad;0011 no aplicada, esperar nueva captura visible/confirmacion. API/UI sin reinicios/Wizard-empaquetador post-F12.

**Contrato implementado en codigo y validado localmente, no migrado/homologado.** [Acta24 resultado](03-estado-actual-y-roadmap.md#f12-corte1-implementado-y-validado-localmente-2026-11-26): PG0639/107 omitidas/Ruff/pip/Angular224/build433.28kB/visual34-78 y374 muestras de contraste activo aprobados. Pruebas SQL F12 preparadas pero omitidas; no PG1/UUID/admin/captura/SQL en origen ni reinicio8000-8443. Cero sellos F8-F12/maintenance/8445,55 pins/hashes/protegidos preservados.0011 no aplicada/72 proyectadas; listo para nueva captura/confirmacion antes de Corte2, no cierre F12 ni homologacion ClamAV/agente/proveedores. F8-F11 cerradas/origen conocido0010/67/11 terminales/wizard-empaquetador post-F12.

[Acta24](03-estado-actual-y-roadmap.md#24-f12-autorizada-en-dos-cortes-2026-11-26) autoriza implementar RF-34/RF-35/RN-19/RN-20, no migrar ni habilitar en origen en Corte1. F8-F11 cerradas/head0010/67 tablas/11 releases terminales preservados.0011 propuesta aditiva,72 tablas proyectadas/no instaladas; sin seeds. Flags imports/executive_reports/advanced_operations ausentes o apagados deniegan en servidor hasta activacion explicita en Modulos; no sustituirlos por defaults UI. Wizard/empaquetador in-house despues del cierre final post-F12. No PG1/UUID/admin/captura/reinicio8000-8443/powershell.exe en Corte1.

Importacion: A/G planes/objetivos y A/L tareas de alcance, C403. POST /api/v1/imports recibe entity_type/format(csv|xlsx)/content base64/idempotency_key UUID/reason; solo AV fail-closed, analisis y staging cifrado, nunca dominio. GET /imports y /imports/{id} pagina/metadatos sin archivo original ni ciphertext. POST /imports/{id}/dry-run recibe expected_version/mapping allowlist/reason y devuelve headers/errores tipados row-column-code/preview_hash/config_hash sin ejecutar formulas. POST /imports/{id}/commit recibe expected_version/preview_hash/idempotency_key/reason; mismo resultado ante reenvio identico confirmado,409 si cambia clave/hash/estado o snapshot de configuracion/permisos/referencias. Commit atomico por lote bajo locks canonicos, sin upsert, truncado ni aplicar filas buenas cuando hay errores. Todos los ID referenciados deben existir y ser visibles; el lote no fabrica FKs de entidades aun no creadas.

Limits requeridos de security_policies: import_max_rows1..1000/import_max_bytes1..10485760/export_max_bytes1..16777216, subordinados a techos de release. Import100 columnas/100000 celdas/64MiB expandidos/ZIP ratio<=100, UTF-8/una hoja visible, sin macros/formulas/nombres definidos/enlaces externos/objetos activos/XML externo. Antivirus fresco/limpio obligatorio; ausente/error/desconocido503, malware422. Allowlist usa DTO de alta existentes y referencias/catalogos explicitos; excluye original_due_date/completed_at/historia/roles/estado final. Alta deriva original desde due_date, sin alterar hechos previos. Staging expira y solo guarda contenido/filas cifrados; GET no devuelve secretos ni registros fuente completos. Preview revalida campos personalizados obligatorios/etiquetas y reglas de dominio sin INSERT de dominio. Fechas civiles ISO, version y metadata explicitas, sin defaults de negocio inventados.

Reportes: POST /api/v1/executive-reports con evaluation_id final/format(pdf|xlsx)/idempotency_key/reason; GET listado/metadatos y GET /{id}/content reautorizan propietario/rol/departamento actual y vigencia. A/G/L dentro de F6, C403. Solo foto final original con summary/metrics/calculation_version/zona/corte y sus items sellados, no recalculo ni ranking. Limite export_max_rows+1 y minimo(policy.export_max_bytes,16MiB),413 sin truncar. XLSX escribe texto como texto y neutraliza prefijos peligrosos; PDF contenido escapado sin HTML arbitrario/JS/red/recursos remotos, no sustituye caracteres silenciosamente. Resultado temporal cifrado, sin archivos publicos ni rutas/ciphertext por GET. Auditoria fail-closed antes de transportar y fallo de transporte registrado.

Operacion: GET /api/v1/admin/operations/health, /backups y /jobs solo admin; POST /backups y /backups/{id}/verify requieren reautenticacion/expected_version/idempotencia/reason y agente independiente autenticado/capacidad aprobada. GET /principals devuelve catalogo minimo de actores activos sin exigir recurrence ni crearlos. GET/POST /agent, POST /agent/tests, /agent/activate y /agent/deactivate mantienen secreto write-only, reautenticacion/version y activacion de revision probada en10min. Runtime nunca invoca shell/pg_dump/restore/Alembic ni guarda credenciales administrativas. Agente ausente/no aprobado no simula exito y devuelve503; solo comandos fijos/destino privado aprobado, restore siempre aislado, sin sobrescribir origen. GET/POST /retention-policies y PATCH /retention-policies/{id} con version/reautenticacion/categoria/minimum_days/legal_hold/responsable/approval_ref/reason. Configurar dias nunca purga evidencia/historia/originales/finales/releases; limpieza de staging caducado requeriria capacidad separada y auditada, no implementa DELETE de historia ni purga automatica.

Auditoria F12 explicita en0011: creacion/preview/commit/expiracion de imports, preparacion/descarga/fallo de reportes, cambios de retencion y solicitudes/resultados de operaciones/jobs. expected_version409 conserva formulario y bloquea reenvio hasta descarte/recarga; errores application/problem+json sin valores de entrada, SQL, tokens, rutas o trazas. UI Material21/tokens OCOTE/radios8px, teclado/foco/contraste verificables; no se acredita AA completa por compilar. Dependencias Python nuevas fijadas con hashes bajo excepcion confirmada, sin actualizar55 pins previos. Implementacion/gates aun en curso; no declarar Corte1 listo por documentar estos contratos.

### Contrato F11 Autorizado (2026-11-26)

**F11 cerrada local/sintetico tras04, no homologacion operativa.** [Acta23](03-estado-actual-y-roadmap.md#cierre-f11-tras-recuperacion-intento04-2026-11-26): restores reales/catalogos/ACL/grants/boveda/preservacion y CAS terminal aprobados, release succeeded/complete/version2 en0010/67 tablas. Mantenimiento retirado al final/cero UUID y sellos/evidencia original conservada; API real200/200/403 y HTTPS8443/bundle200 con certificado local validado/8445 cerrado. No proveedores activados, identidad real homologada ni E2E por navegador integrado (confianza del certificado pendiente en ese cliente). Invariantes de datos/sesion/SSL/Secure intactos; F12 bloqueada sin autorizacion/wizard-empaquetador posteriores a F12.

**F11: preparacion integral04, no cierre contractual.** [Acta23](03-estado-actual-y-roadmap.md#preparacion-f11-intento04-con-auditoria-integral-2026-11-26): equivalencia constante completa/por elemento para los dos indices y dos triggers conocidos, sin relajar unicidad/columnas/NULLS/predicado/funciones guard. ACL/seguridad/vistas/politicas/secuencias y condiciones pre-CAS reforzadas;167 pruebas/Ruff/pip aprobados y auditoria READ ONLY de catalogo/dump/grants/boveda. Sin otro bloqueo cosmetico confirmado, restore/terminal real aun no acreditado. Esperar nueva captura visible y confirmacion para04; mantenimiento/cero sellos/evidencias intactos/F11 abierta/F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: intento03 bloqueado, no cierre del contrato.** [Acta23 vigente](03-estado-actual-y-roadmap.md#recuperacion-f11-intento03-bloqueada-en-indice-f8-2026-11-26): RESTORED_INDEX_DEFINITION_DIFFERS/uq_f8_local_kind antes de CAS/terminal, con ambos DDL saneados mostrando casts por elemento no habilitados en F8. La autorizacion anterior limito esa forma al indice F11; no ampliar equivalencias con la captura consumida ni afirmar exito de validaciones no alcanzadas. Release validation/running/version1 en0010, mantenimiento intacto/API detenida/cero UUID y sellos; otra decision/correccion validada/captura para continuar. F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: preparacion03 local, no cierre de contrato.** [Acta23 vigente](03-estado-actual-y-roadmap.md#preparacion-f11-intento03-con-diagnostico-ddl-2026-11-26): nueva equivalencia de arrays constantes con casts por elemento solo en uq_f11_provider_name_scope; claves/expresiones/predicado/NULLS/pg_index siguen estrictos. Errores registran ambos DDL saneados de indice/triggers conocidos sin filas/secretos.135 pruebas/Ruff/pip aprobados, dump/catalogo actual coincidentes; no prueba de causa literal del fallo02 ni de restore. No administracion antes de otra captura visible y confirmacion; mantenimiento intacto/cero sellos/F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: recovery02 ejecutado/bloqueado, no cierre de contrato.** [Acta23 vigente](03-estado-actual-y-roadmap.md#recuperacion-f11-intento02-bloqueada-en-indice-2026-11-26): recorded rechazo definicion de uq_f11_provider_name_scope antes de CAS/terminal; propia release sigue validation/running/version1 en0010. No equivalencia/homologacion por pruebas locales, ni reaplicar0010/reapertura; mantenimiento intacto/API8000 detenida/cero UUID y sellos confirmados tras finally. Nueva decision antes de correccion/reintento y nueva captura visible; F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: correccion local del comparador, no cierre de contrato.** [Acta23 vigente](03-estado-actual-y-roadmap.md#comparador-f11-corregido-y-validado-localmente-2026-11-26):96 pruebas/Ruff aprobados; equivalencia de arrays literales limitada y sin omitir diferencias de catalogo/guardas/funciones. Contratos y0010 intactos; solo catalogo READ ONLY/ROLLBACK, sin escrituras/restores/reapertura/captura. Mantenimiento intacto/sellos F8-F11 ausentes/API8000 detenida; esperar nueva entrada visible del titular. F11 no cerrada/F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: recovery ejecutado/bloqueado, no cierre de contrato.** [Acta23 vigente](03-estado-actual-y-roadmap.md#recuperacion-f11-bloqueada-en-recorded-2026-11-26): before restaurado sin upgrade; recorded rechazo indexes/triggers antes del CAS/terminal. Origen0010/67 tablas/11 releases/propia validation-running-version1 preservados; mantenimiento/API8000 detenida conservados, cero UUID/sellos tras revocacion finally. No relajar invariantes ni atribuir equivalencia/corrupcion sin prueba; sin reaplicar0010/reapertura/homologacion. Nueva decision antes de correccion/reintento y captura privada visible nueva; F12 bloqueada/wizard-empaquetador posteriores a F12.

**Preparacion de contingencia, no ejecucion:** [acta23](03-estado-actual-y-roadmap.md#preparacion-de-contingencia-f11-sin-ejecucion-2026-11-26).59 pruebas locales/Ruff focal aprobados; diagnostico exacto del fallo original aun pendiente. Contratos y0010 intactos, sin SQL/captura/UUID/recovery ni reapertura; F11 no cerrada/F12 bloqueada. Mantenimiento presente/API8000 detenida/sellos F8-F11 ausentes, UUID0 es medicion anterior.

**Estado vigente: contingencia tras aplicar0010, sin cierre.** [Acta23](03-estado-actual-y-roadmap.md#release-f11-bloqueada-tras-aplicar0010-2026-11-26) sustituye estados inferiores: UUID2/26.99s, PG1536/0 fallidas/918.73s; release fallo durante recorded tras drenaje/before/restore/migracion/no-op. Origen0010/67 tablas/11 releases, propia F11 validation/running/version1; mantenimiento conservado/API8000 detenida. Cero UUID/sellos F8-F11; tablas nuevas vacias/raiz y hash before comprobados, verificacion final bloqueada. No declarar RF homologados ni F11 cerrada por PG1: no reinicio/apertura/retirada de mantenimiento o reutilizacion de sellos,0010 ya inmutable. Recuperacion requiere decision explicita y nueva captura; F8-F10 cerradas/F12 bloqueada/wizard-empaquetador despues de F12. Reglas de seguridad y contratos siguientes intactos.

**Evidencia vigente tras PG1 bloqueado:** [acta23](03-estado-actual-y-roadmap.md#pg1-f11-bloqueado-y-correcciones-locales-2026-11-26) sustituye resumenes F11 inferiores en lo actualizado. UUID2 aprobadas/28.41s; PG1 previo528/7 fallidas/865.64s, sin release/drenaje. Corregidos localmente IP de fixture, vocabulario cerrado de auditoria en0010 y orden/contexto del test webhook, sin reducir CIDR/alcance/firma/auditoria/tiempos reales. PG0433/103 omitidas/12 advertencias/15.44s y Ruff/pip/diff aprobados; sellos F8-F11 y residuos operativos de archivos ausentes, evidencia conservada. No nueva conexion PG ni cambios de servicios. Nueva captura visible propia antes de UUID/PG1 y release solo si ambos aprueban; F11 abierta/0010 sin aplicar/origen conocido0009/58 tablas/10 releases. F8-F10 cerradas/F12 bloqueada/wizard-empaquetador despues de F12; sin homologacion por estos checks.

F11 en implementacion parcial, no migrada/cerrada. RF-23 solo GitHub/GitLab, RF-24/25 y RN-10/11/12/D10/11/12/13/15; RF-26 sync y Bitbucket no incluidos. F8/F9/F10 cerradas/origen conocido20261126_0009/58 tablas/10 releases,67 proyectadas/0010 no aplicada; F12 bloqueada/Setup Wizard y empaquetador in-house posteriores a F12. [Acta23](03-estado-actual-y-roadmap.md#23-f11-autorizada-inicio-y-dependencias): backend/API/worker y UI21 en codigo. Evidencia previa PG0:406 aprobadas/94 omitidas,152 F11 focales, Angular213/213/build432.79kB/Ruff/pip aprobados. Driver visual reparado/matriz aislada68 capturas1280/360 CSS/142 peticiones API interceptadas/cero errores/8445 cerrado. Sin BD real/captura administrativa/UUID/PG1/release/reinicio8000-8443 en este paso. Contratos siguientes siguen siendo objetivo completo por verificar; flags no habilitables, compatibilidad workers previos0010/herramientas/gates/semantica PG pendientes, sin homologacion.

- Flags propuestos sso/devops/api_keys/outgoing_webhooks apagados por ausencia hasta activacion explicita en Modulos; capacidades aun no instaladas no se pueden activar. Conectores tipados, configuracion/auditoria atomicas con reason/expected_version,409 conserva/bloquea hasta descarte/recarga. Prueba no activa, activacion exige misma revision probada hace<=10min y destinos/audiencia autorizados; no proveedores ni defaults inventados. Secretos cifrados AES-256-GCM en boveda, GET sin secreto/ciphertext, omitir secreto al editar conserva el existente.
- SSO: OIDC Code+PKCE/state/nonce/JWKS/issuer/aud, SAML firma/audience/recipient/InResponseTo/expiry y replay persistente, LDAP LDAPS/STARTTLS con CA/hostname/filtros escapados. Librerias mantenidas obligatorias, no XMLDSig/LDAP propios. Issuer+subject estable, sin auto-link por email; vinculo existente confirmado con reautenticacion y prueba de ambas identidades. JIT desactivado sin mapeo probado, solo lider/colaborador con departamento explicito; nunca auto-admin/gerente. Acceso local de emergencia probado y revocacion de sesiones/ventana IdP acordada son gates de activacion. Finaliza en sesion OCOTE con cookie refresh/CSRF/access en memoria/Web Locks intactos, sin tokens IdP en storage/logs. Excepcion CSRF SAML solo callback correlacionado, nunca bajar Secure/origen.
- Prueba SSO reciente: OIDC auth_time y SAML AuthnInstant firmados obligatorios, tolerancia30s respecto al servidor; prompt/max_age/ForceAuthn no sustituyen esa comprobacion. Callback sin sesion/cookies; finish same-origin exige cookie browser-bound Strict/HttpOnly/Secure y consume una sola vez. Refresh conserva identidad/instante/deadline federados, nunca amplia la ventana IdP. Revocar un vinculo cierra solo sus familias, preservando sesiones locales y otros vinculos; flags/proveedor/usuario/departamento se revalidan en cada uso.
- JIT proyecta unicamente atributos nombrados por el administrador y perfil minimo cifrado, nunca claims completos; rechaza correo existente sin vinculo y mapeos ambiguos/privilegiados. Prueba administrativa exige ambas reautenticaciones locales, confirmacion de revocacion, mismo actor/navegador al finalizar y no crea usuario/sesion; resultado duradero ligado a revision/configuracion/token_version de emergencia. Activar revalida emergencia activa/no bloqueada y prueba exacta de<=10min. Cambio de contexto rechaza, no habilita por haber probado.
- DevOps: configuracion solo admin; vincular/desvincular logicamente commits/ramas/PR-MR a tarea solo con permiso servidor y alcance actual. Verificar repositorio/ID con proveedor autorizado antes de persistir, URL derivada permitida, identidad externa inmutable y expected_version al desvincular. Webhook entrante<=1MiB verifica autenticidad especifica proveedor, dedup por delivery_id/body_hash y rechaza colision; no HMAC ficticio en GitLab. Ningun evento cambia etapa/avance/fechas/originales/fotos ni cierra tareas/subtareas.
- API keys: solo admin emite/rota/revoca para service_principal con responsable delegante vigente, minimo256 bits/prefijo publico/HMAC con pepper protegido, valor completo una sola vez. Expiracion explicita1..90dias, scopes allowlist inicial tasks:read/tasks:create/tasks:update_metadata, interseccion de alcance aprobado del principal/departamentos y permisos vigentes del delegante en cada peticion. Sin login/refresh, admin, secretos, binarios, evaluaciones finalizables, movimientos/cierres/reprogramacion por key. Mismos comandos/version/historia y actor tecnico inequívoco; revocacion inmediata, CIDR opcional no sustituye autorizacion.
- Keys F11 tambien sellan token_version del principal/propietario al emitir: desactivar o cambiar version invalida la delegacion, nunca amplifica scopes. Departamentos activos y alcance vigente se intersectan antes de consultar/paginar; colaborador solo asignadas y gerente sin creacion/edicion. Rate explicito en BD/serializado por key; autenticar HMAC antes de evaluar scope. Metadatos de tarea solo titulo/descripcion/prioridad con expected_version/motivo, sin cambio de asignacion/etapa/fechas/cierre.
- Webhooks salientes: solo admin configura/testea/activa/consulta/reenvia. HMAC-SHA256 sobre timestamp y bytes exactos, key_id/event_id/attempt_id/version y ventana5min; secreto write-only rotatorio. Outbox atomico/red fuera de transaccion, leases/fencing y dedup destino/evento, at-least-once. Retry conserva event_id y cambia intento/firma;408/429/5xx/transporte reintentables con Retry-After acotado y backoff RN-11, otros4xx dead-letter. Replay auditado crea nuevo intento ligado sin reabrir terminal ni modificar dominio. HTTPS/DNS/IP fijados y limites en prueba y en cada intento, sin redirects ni proxy arbitrario.
- Suscripcion explicita eventos/departamentos/responsable/base5..300s/max_delay300..86400s/max_attempts1..10; worker proyecta solo IDs/tipo/version/instante, no copia payload arbitrario del outbox. Consultas administrativas no devuelven cuerpo/secreto. Replay exige version terminal/idempotency_key y alcance/eventos vigentes, conserva cuerpo/evento y crea otra entrega ligada con clave actual. Lease90s vencido registra intento ambiguo antes de reintentar; rate cuenta intentos y reservas bajo bloqueo del conector, sin afirmar exactly-once.

Contratos /api/v1 propuestos: admin GET/POST /integrations/configs, PATCH /integrations/configs/{id}, POST .../test y .../activate; GET /integrations/configs/{id}/checks; POST /auth/sso/{config_id}/start, GET/POST /auth/sso/{config_id}/callback y POST /auth/sso/{config_id}/ldap segun protocolo; GET/POST /external-identities y POST /external-identities/{id}/revoke con reautenticacion/alcance; GET/POST /tasks/{id}/external-links y POST .../{link_id}/deactivate; POST /integrations/devops/{config_id}/events con autenticidad proveedor; admin GET/POST /integrations/api-keys y POST .../{id}/rotate o /revoke; API tecnica separada GET/POST /service/tasks y PATCH /service/tasks/{id}; admin GET/POST /integrations/webhook-subscriptions, PATCH .../{id}, POST .../{id}/ping o /replay y GET /integrations/webhook-deliveries. Ninguna API key autentica rutas humanas; schemas finales/pruebas negativas antes de habilitar endpoints.

Bloqueo inicial comprobado: faltan librerias OIDC/SAML/LDAP mantenidas, y backend/requirements.lock esta protegido. No instalar paquetes fuera de lock ni simular SSO; excepcion acotada pendiente de decision explicita del titular. Pruebas vivas requieren configuracion/destino e identidad de prueba aprobados, secretos solo captura privada; no homologacion por mocks ni cierre mientras falte un protocolo autorizado.

**F10 cerrada local/sintetico (2026-11-26).** RF-21/22/26 feeds/32 y RN-08..10/13/18 en alcance F10 verificados: UUID0008->0009/no-op/protecciones2 aprobadas/12.32s, PG1 final346 aprobadas/0 fallidas/776.26s. Release2dba12c3-8b0e-4ea5-95c0-99857261562f aplicada/head0009/58 tablas/10 releases terminales; ocho tablas nuevas vacias/sin seeds, datos/contratos/roles/grants/historia preservados. Tres backups/restores/boveda/no-op verificados; cero UUID/sin mantenimiento y relevos F8/F9/F10 revocados/ausentes. API8000 live/ready200/403 sin token, Angular21/F10 https://localhost:8443/proxy200/bundle/chunks comprobados,8445 cerrado y SSL/AUTH_ORIGIN/Secure intactos. [Cierre acta22](03-estado-actual-y-roadmap.md#cierre-f10-tras-la-release0009) gobierna; estados F10 inferiores anteriores historicos en lo sustituido.0001..0009 inmutables; no repetir apply0009 ni administracion sin nueva autorizacion/captura. No homologacion cliente/proveedor/custodia/ClamAV; cargas cerradas, F11..F12 bloqueadas y wizard/empaquetador posterior a F12.

**F10 permanece abierta tras primer PG1:** ensayo UUID/no-op/protecciones2 aprobadas; PG1:342 aprobadas/3 fallidas/881.35s, sin release0009. Correcciones locales mantienen outbox append-only/grants minimos, no-store y readiness contra head del artefacto; no cambian contratos/RF/RN. PG0 actualizado252/94/Ruff/pip limpios, PG1 corregido aun pendiente. [Acta22](03-estado-actual-y-roadmap.md#ensayo-postgresql-f10-bloqueado-antes-de-release) registra revocacion F8/F9/F10, origen0008/50 tablas/9 releases/cero UUID/sin mantenimiento y nueva captura privada visible explicita requerida. No cierre/homologacion; F11..F12 bloqueadas y wizard/empaquetador despues de F12. Estados de captura/PG inferiores anteriores historicos en lo sustituido.

**Evidencia tecnica F10 previa a administracion:** contrato implementado en backend/API/Angular y0009 aun sin aplicar; PG0:251/94 omitidas/Ruff/pip, Angular192/192/build431.22kB y visual sintetico38 capturas1280/360 CSS/78 peticiones/cero errores. Diez escenarios PG F10 recogidos pero no ejecutados; no demuestra constraints PostgreSQL, transporte real ni homologacion. [Acta22](03-estado-actual-y-roadmap.md#avance-tecnico-f10-previo-a-administracion) conserva el estado y gates pendientes; contratos, permisos y formulas no cambian por estos resultados.

**F10 autorizada/en curso (2026-11-26), no cerrada ni migrada.** RF-21/22/26 feeds/32, RN-08..10/13/18 y D11/D13/D15; SMTP/Slack/Teams/Telegram, sin ampliar a otros proveedores/sync F11. F8/F9 cerradas/origen0008/50 tablas/9 releases preservado.0009 aditiva propuesta, ocho tablas nuevas sin seeds, flags apagados hasta Modulos; contratos F10 siguientes y acta22 gobiernan. F11..F12 bloqueadas, wizard/empaquetador despues de F12; bloqueos F10 inferiores historicos. Pruebas reales requieren destinos/secretos explicitos, no homologacion por transporte sintetico.

**F9 cerrada local/sintetico (2026-11-26).** RF-27..31/33/RN-13..18 en alcance F9/D13/D15 implementados y verificados: UUID0007->0008->no-op/preservacion/protecciones2 aprobadas/13.01s y PG1 final294 aprobadas/0 fallidas/528.27s, una advertencia conocida. Release bf0b4ae8-d7c4-41d4-aeaf-41f64cc19723 aplicada/head0008/50 tablas/9 releases terminales; datos previos preservados y18 tablas nuevas vacias/sin seeds. Tres backups/restores/grants/boveda/no-op verificados, cero UUID/sin mantenimiento y ambos sellos revocados/ausentes. API8000 live/ready200, Angular21/F9 https://localhost:8443/proxy ready200/bundle comprobado,8445 cerrado; AUTH_ORIGIN/SSL/Secure intactos y arranque sin PGPASSWORD. PG0 previo210/84/Ruff/pip y Angular186/build/visual38 conservados.0008 inmutable, no repetir apply ni administracion sin nueva autorizacion/captura privada explicita. Evidencia4b8ff633-7a73-43f3-af0e-cfb7c29c7b2c/acta21; pendientes/resultados inferiores anteriores son historicos. No homologacion cliente; F10..F12 bloqueadas y wizard/empaquetador posterior a F12.

**Drenaje F9 nativo verificado, release pendiente:** PowerShell bloqueado ya no es dependencia de f9_local. Listener/propiedad del checkout verificados por Win32 sin detener origen; nueve pruebas/Ruff aprobados y PG0 actualizado207/84. Preflight inicial rechazo factory relativo y revoco relevos; requiere nueva captura privada explicita antes de PG1/UUID/release. Preview8445 cerrado. No cambia permisos de dominio ni acredita PostgreSQL por pruebas unitarias.

**F9 autorizada/en curso, no cerrada:** [acta F9](03-estado-actual-y-roadmap.md#21-f9-autorizada-ejecucion-en-curso), RF-27..31/33/RN-13..18 solo alcance F9/D13/D15. Codigo de0008/18 modelos/servicios/API/Angular implementado, aun sin ensayo PostgreSQL F9 aprobado ni release. PG0:198 aprobadas/84 omitidas, Ruff/pip limpios; Angular186/186/build421.93kB iniciales y visual38 capturas1280/360 CSS aprobados con API sintetica. RN-14 bloquea cierre, no avance/fechas; RN-16 conserva siete tipos y plan/objective/task; RN-17 incluye objetivos/profundidad<=5, revisiones y menciones literales con alcance actual. Una captura privada final pendiente para ensayo UUID primero, PG1 y release. No cambia IDs/roles/RN-01..07 ni autoriza F10..F12/wizard/empaquetador. Origen conocido0007 preservado y F8 cerrada.

**F8 cerrada local/sintetico:** [acta20](03-estado-actual-y-roadmap.md#estado-f8-tras-la-release0007), release0007 aplicada/32 tablas/8 releases terminales; **PG1 final223 aprobadas/0 fallidas**,596.53s/una advertencia conocida. Flush transaccional del reset validado sin commits adicionales/DDL. PG0 previo147/76 omitidas y Ruff/pip aprobados; Angular175/build/visual1280-360 CSS previos conservados.32 tablas/configuracion/instancia/raiz y codigo durante PG1 sin cambios, cero UUID restantes; live/ready/8443 en200. Relevo revocado inmediatamente y ausente; no mas UUID/admin sin nueva autorizacion/captura privada. No cambia IDs/roles/formulas/RN-01..07 ni autoriza F9..F12 restantes o entrega cliente; proveedores/custodia/ClamAV reales pendientes, cargas cerradas. Estados F7/F6 siguientes historicos.

### Contrato F8 implementado

RN-09: configuracion BD tipada/revision global BIGINT, politicas dinamicas de contrasena/sesion absoluta/inactividad/bloqueo y paginacion/limites con techos fijos. Blocklist comprometidas offline NCSC/SecLists MIT, commit1a7bb9127eca9e6ff2fc0301c597fe6e16a0cb56,99840 lineas/97747 normalizadas y SHA256 c2e5696882c603b76bb67a47ee970897e5a76fc4c3f5547abe3d0ca340c576e0; comprobacion fija, ausencia/alteracion503. No pretende conocer toda filtracion futura ni transmite contrasenas. Reautenticacion sensible comparte contador/ventana/bloqueo persistentes auditados; configuracion ausente falla cerrado salvo admin de emergencia para capturarla. Flags habilitan exclusivamente codigo instalado; desactivar altas no borra hechos ni impide cierres pendientes. Sin configuracion sintetica/defaults en origen.

Branding conserva organization_name en system_settings; nuevo nombre max120 y legado121..160 solo sin alteracion. Logos privados PNG/JPEG <=1MiB, escaneo antes/despues de recodificar sin metadata; GET autenticado/no-store, sin ciphertext ni secreto a SPA. Tres JPG oficiales intactos y derivados reproducibles: completo login, texto >=1280 CSS, isotipo360/favicon; fallback OCOTE y vista previa institucional. Tokens editables solo primary/primary-dark/on-primary/focus; contraste sRGB sin redondear >=4.5 en normal/hover/outline/foco/error, semanticos fijos. Revision tecnica automatizada/visual, no certificacion integral WCAG AA cliente.

RN-10: adaptadores S3 SigV4 y Azure Shared Key con TLS/egress/IPs/destino privado, credenciales write-only y prueba/activacion separadas. Activacion actual <=10min sustituye15min F7. Pruebas con transporte sintetico, no proveedor externo homologado ni identidad administrada Azure. Sin purga/retencion finita. RN-13 adelantada solo calendario organizacion/departamento, weekday_mask/herencia/festivos anuales y desplazamiento natural/habil; devuelve date, no reescribe fechas originales y rechaza overflow civil422. Nada de feeds/recurrencia/envios F9. Custodia/ClamAV/proveedores reales pendientes; cargas cerradas. Wizard/empaquetado despues de F12.

Estado vigente: [incremento F7 acotado completado](03-estado-actual-y-roadmap.md#cierre-del-incremento-f7-acotado), head0006/26 tablas/siete releases, preservacion verificada. Boveda AES-256-GCM write-only/rotacion DEK, proveedores BD locales probados/versionados, custodia/salud cliente y consola Angular implementados. PG0:105/73 omitidas, PG1:178 aprobadas, Angular171/build/visual1280 y360 CSS/Ruff/pip aprobados; API live/ready200, relevo administrativo eliminado. Sin custodios/proveedores ficticios: custodia incompleta y cargas cerradas. Setup Wizard/empaquetador in-house diferidos al cierre final posterior a branding/F8..F12; fases aun no autorizadas. Los contratos empresariales conservan sus IDs y siguen pendientes fuera de este incremento; menciones doc-only/F7 bloqueada e inventario F6 siguientes son antecedentes. No homologacion operativa, ni aceptacion de21 alertas moderadas por inferencia.

Contrato aplicado F7 minimo: endpoints /api/v1/admin segun [runbook](../backend/README.md#plataforma-f7-instalada), standalone /administracion/infraestructura solo admin; reason/expected_version/auditoria y409 con retencion/bloqueo hasta descarte/recarga. Guardar proveedor no prueba ni activa; activar exige prueba de su config_revision <=15min, fallo queda inactivo/historial. Cada upload vuelve a validar/escanea, sin fallback EVIDENCE_*; cambio de storage con objetos exige migracion separada. Custodia admite faltantes, prohibe nombres/contactos duplicados normalizados y no certifica capacitacion/restore. GET de boveda solo metadatos, secreto exacto en PUT sin respuesta ni logs, sin decrypt; rotacion DEK conserva historia. No migracion automatica de claves de autenticacion ni instalacion/configuracion de ClamAV real por declarar el contrato.

Version documental: 2.1. Fecha de corte: 2026-11-25. Base instalada F1-F6: head20261125_0005,19 tablas de dominio/20 contando Alembic. La seccion8 especifica evolucion empresarial futura; esta sesion autoriza solo documentacion, no F7+, migraciones, conexiones ni producto desplegado.

## 1. Proposito y gobierno SDD

OCOTE proviene del nahuatl _ocotl_, pino resinoso que ilumina el camino. Constancia, claridad y trazabilidad orientan un sistema de Gestion de Planes, Ejecucion Operativa y Evaluacion Gerencial para BI, TI, Inventarios, Compras, Contabilidad, Operacion y otros departamentos configurados.

La identidad de planes anuales se conserva, pero el producto gestiona tambien horizontes semestrales, trimestrales, mensuales y personalizados, incluso entre anios. No existe un unico ciclo anual obligatorio.

El producto permite entender que se comprometio, que se entrego, cuando se entrego y que cambio durante la ejecucion. No equipara actividad, volumen de tarjetas o tiempo conectado con productividad individual.

Fuentes normativas complementarias:

- Este documento gobierna comportamiento, lenguaje visual, contratos y aceptacion.
- [02-arquitectura.md](02-arquitectura.md) gobierna persistencia, seguridad y despliegue.
- [03-estado-actual-y-roadmap.md](03-estado-actual-y-roadmap.md) gobierna evidencia actual, secuencia, riesgos y puertas de ejecucion.
- [04-entorno-y-portabilidad.md](04-entorno-y-portabilidad.md) gobierna preparacion local, credenciales exclusivas de desarrollo y retomado en otra computadora.
- [05-paquetizacion-instalacion-y-actualizaciones.md](05-paquetizacion-instalacion-y-actualizaciones.md) gobierna paquete/instalacion local o gestionada, exportaciones/integraciones y protocolo de release del cliente.

Una discrepancia bloquea la fase afectada: se resuelve en los documentos afectados antes del cambio de codigo. Cada implementacion enlazara requisito `RF-*`, regla `RN-*`, pruebas y evidencia de aceptacion. Cambios de alcance requieren decision registrada, analisis de migracion y actualizacion de contratos antes de implementarse. OpenAPI sera derivado de esta base y versionado con pruebas de contrato; no la sustituye silenciosamente.

### Decisiones y supuestos controlados

| ID  | Base normativa                                                                                                                                                   | Confirmacion requerida                                                                                                              |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| D01 | Una organizacion, rangos/horizontes configurables, multiples planes y cruces de anio; zona operativa en system_settings.organization_timezone; sin multitenencia | America/Mexico_City y ejemplos del nucleo ratificados F3; ORGANIZATION_TIMEZONE solo bootstrap |
| D02 | Cada usuario tiene un rol y como maximo un departamento; `gerente` tiene lectura global                                                                          | Confirmada expresamente para F2 local el 2026-11-24: departamento obligatorio lider/colaborador; custodia/bootstrap reales pendientes del operador |
| D03 | Avance con pesos iguales; evaluacion departamental sin ranking individual ni nota compuesta | RN-06 y denominadores ratificados expresamente F6 local el 2026-11-25 |
| D04 | Etapas/transiciones globales y catalogos en BD; cierre irreversible; roles/formulas no configurables | Semanticas F2 y cierre/fechas F3 confirmados; sin seeds. Evidencia pendiente F5 |
| D05 | Evidencia privada PDF/PNG/JPEG con techo 10 MiB; exportacion interna JSON/CSV; sin conexiones a sistemas externos en MVP                                         | Base de privacidad/retencion aprobada el 2026-11-24 en guia 05, seccion 3.1; no habilita datos reales, cargas ni aprobacion legal; escaneo fail-closed antes de F5 |
| D06 | Desarrollo portable 18.4; cliente soporta PostgreSQL 18 local/contenedor o gestionado remoto; base exacta ocoteAppDatabase                                       | Objetivos de diseno RPO <=24 h/RTO <=4 h y responsable LUIS ANGEL VALLEJO - DESARROLLADOR aprobados; sin suplente bajo excepcion local hasta 2026-12-24; restore local probado, homologacion productiva pendiente |
| D07 | Angular18.2 restringido; no actualizar automaticamente | Soporte/61 alertas son riesgos separados conservados por F4 local/sintetico hasta 2026-12-24; roadmap7/10 |
| D08 | Evaluaciones finales inmutables, corte al generar y cohorte por original | Ratificada F6 local el 2026-11-25: calendario manual, admin/gerente responsable de cada operacion; corte real, no reconstruccion historica |

Ratificaciones expresas del titular el 2026-11-24: D01; base D05 y objetivos/responsable D06; excepciones D06 sin suplente y D07 por fin de soporte y, separadamente tras audit, 61 alertas npm. La autorizacion posterior F2 confirma D02/D04 en los terminos siguientes. Detalle en [guia 05](05-paquetizacion-instalacion-y-actualizaciones.md#31-base-aprobada-de-privacidad-y-recuperacion-d05d06), [acta F1](03-estado-actual-y-roadmap.md#7-cierre-formal-f1-local) y [evidencia F2](03-estado-actual-y-roadmap.md#8-identidad-y-administracion-f2-local). No firmas de seguridad/legal/TI productiva ni aprobaciones D03/D08. Una puerta sin decision permanece cerrada; vencer excepcion no la renueva.

## 2. Alcance y permisos

### Autorizacion F2 del 2026-11-24

El titular autoriza expresamente F2 local/sintetico y confirma D02 (un rol, departamento obligatorio para lider/colaborador) y D04 (etapas globales, inicial open sin requisitos, terminal completed unica, aristas sin gerente y con admin). No autoriza F3-F7 ni cambia las excepciones con vencimiento 2026-12-24. Esta decision sustituye la puerta F2 pendiente del acta F1, no sus evidencias historicas.

No se ejecutan seeds de departamentos, usuarios, etapas, transiciones, prioridades, horizontes ni parametros. El primer admin se provisiona exclusivamente mediante CLI local controlada, con identidad y password introducidos por el operador, sin defaults ni secretos en argumentos/logs. Nombre organizacional, limites y etiquetas se introducen expresamente por admin; America/Mexico_City es la zona oficial elegida, no un override de entorno sobre BD.

La instalacion vacia puede estar incompleta: exactamente cinco horizontes de codes estables RN-01, prioridad normal activa, cuatro claves RN-07 y grafo valido con inicial/terminal son requisitos de configuracion completa, no filas que una migracion deba inventar. La configuracion atomica del workflow permite introducir el grafo completo sin estados intermedios invalidos. Ninguna operacion F3 se habilita en F2; la salud tecnica no certifica que el admin haya completado configuracion. La ratificacion productiva de seguridad/negocio, custodia organizacional y operacion integral siguen pendientes antes de datos reales/F7.

### Autorizacion F3 del 2026-11-24

El titular autoriza implementar, migrar y verificar F3 exclusivamente local/sintetico: seis tablas annual_plans/objectives/tasks/subtasks/task_history/due_date_requests y sus comandos/consultas. Ratifica America/Mexico_City y las formulas RN-01..RN-06 aplicables al nucleo; D03/D08 de evaluacion gerencial siguen pendientes para F6. Se conservan responsable LUIS ANGEL VALLEJO - DESARROLLADOR, vencimiento 2026-12-24 y restricciones sin datos reales, red compartida, produccion/nube ni entradas no confiables. No habilita F4-F7 ni cambia las evidencias historicas F1/F2.

No se introducen defaults/seeds de negocio ni identidades en origen. El admin debe completar bootstrap y configuracion F2 explicitamente; comandos operativos fallan cerrados si faltan parametros/catalogos/flujo. Las pruebas crean sus fixtures solo en destinos UUID aislados. No se modifican helpers locales, base ocote ni releases historicas validas. Etapas que requieren evidencia rechazan entradas con 422 hasta F5, sin aceptar URLs/IDs ficticios ni crear evidence_files. Cada mutacion tarea/subtarea e historia comparte transaccion; una carrera/version obsoleta no deja cambios parciales.

Implementacion y bootstrap posterior observado en [evidencia F3](03-estado-actual-y-roadmap.md#9-nucleo-operativo-f3-local). Fechas ISO YYYY-MM-DD estrictas, timestamps UTC; listas limit1..100/cursor/next_cursor y filtros antes de paginar. Historia created_at/id con cursor de misma tarea. Status-changes admite reason opcional; periodos/fechas/asignacion/decisiones lo exigen. GET auth/me anuncia solo facultades F1-F3; ningun agregado para C. No repetir/sobrescribir bootstrap existente ni confundir ready con configuracion completa.

### Autorizacion F4 del 2026-11-24

El titular autoriza sistema visual y flujos Angular RF-01..05/RF-11 y RN-01..06 de interfaz, incluidos configuracion explicita, solicitudes de fecha y perfil. F4 debe poder presentar una instalacion vacia para que admin la configure: no se inventan ni precargan valores/filas de negocio. Access y CSRF solo en memoria; refresh/logout coordinados entre pestanas mediante Web Locks, sin fallback concurrente inseguro. Origin lo genera el navegador; GET csrf mismo origen envia Referer verificable. Conflictos409 conservan formulario y exigen recarga explicita/version nueva, nunca reenvio automatico de comandos.

Se mantienen backend/head0003, migraciones/helpers/legacy/releases historicas, bootstrap existente y restricciones locales/sinteticas. La excepcion hasta2026-12-24 bajo LUIS ANGEL VALLEJO - DESARROLLADOR cubre esta F4 expresamente autorizada, sin renovacion ni remediacion implicita. F5-F7 no autorizados: ninguna UI Kanban/Timeline/carga de evidencia/analitica/evaluaciones/exports/nube. Evidencia y limites F4 se registran en roadmap10; muestras visuales y tipografia/Material se verifican durante este incremento, no se presumen aprobadas por autorizarlo.

### Autorizacion F5 del 2026-11-24

El titular autoriza expresamente implementar y verificar RF-06/RF-07/RF-08 local/sintetico, incluida revision aditiva0004 bajo backup/migracion/no-op/restauracion aislada. Conserva responsable LUIS ANGEL VALLEJO - DESARROLLADOR y excepcion hasta2026-12-24, sin produccion/nube ni entradas no confiables. No altera0001/0002/0003, helpers, legacy ocote, releases validas ni bootstrap/configuracion de negocio. F6-F7 no autorizados. Autorizar desarrollo no afirma que el operador haya completado configuracion/aceptacion F4.

Contratos F5: GET /api/v1/kanban conserva carriles activos vacios/ordenados, filtros y paginacion por etapa con alcance previo al conteo; C solo sus propias tareas, nunca conteos ajenos. Transicion sigue POST /tasks/{id}/stage-transitions con expected_version/motivo/evidence_ids y sin orden manual persistido. GET /api/v1/timeline pagina proyecciones por tipo plan/objective/task/subtask con mismos filtros; C solo tareas/subtareas asignadas y contexto minimo, no agregados ni consultas de modulos de planificacion. Fechas civiles no se convierten por zona del navegador; cierre UTC se presenta en America/Mexico_City. Sin drag de fechas.

GET/POST /tasks/{id}/evidence y GET /evidence/{id}/content usan autorizacion de tarea; subida solo A/L/C con tarea/plan abiertos y version capturada. Contenido binario acotado, nombre informativo saneado, MIME/extension/firma PDF/PNG/JPEG concordantes y SHA-256; limite vigente evidence_max_bytes leido de BD. Almacen privado y scanner son configuracion tecnica explicita, nunca catalogos/settings sembrados. Cuarentena antes de escanear, publicar solo resultado limpio confirmado; scanner ausente/error/timeout/desconocido devuelve503, malware422, tipo415/tamano413, sin fila disponible ni transicion parcial. No se simula un antivirus real con una comprobacion de firmas. El entorno de pruebas puede inyectar dobles sinteticos identificados como tales, no habilitan cargas operativas por si solos.

Conservacion RN-04/D05: no DELETE ni purga de evidencias publicadas en MVP, tampoco por admin; gestion significa adjuntar/listar/descargar con alcance, no borrar historia. Evidencias validas se conservan al cerrar; descarga autenticada attachment/nosniff sin rutas internas/storage_key. Registro de archivo+version+task_history/audit_events en una transaccion con compensacion del archivo nuevo si falla commit. Solo evidence_files en F5 (18 tablas incluyendo alembic_version); la tabla restante del objetivo19 corresponde a F6 y no se adelanta.

Estado tecnico F5 en [roadmap11](03-estado-actual-y-roadmap.md#11-kanban-timeline-y-evidencias-f5-local):0004 aplicada con protocolo y datos conservados, API/UI verificadas local/sintetico. Raiz privada **fuera del checkout/releases**, ACL nativa Windows/POSIX y subdirectorios quarantine/objects existentes, ClamAV loopback explicitamente configurado. No existen aun esa configuracion/servicio verificados en el entorno: cargas operativas cerradas, no afirmar antivirus real por los dobles de prueba. Guardar scan_engine=clamav, scan_version y scanned_at <= created_at como atestacion tecnica privada append-only; no exponerlos en metadata publica. GET timeline incluye organization_timezone desde BD; UI transforma el instante de cierre a esa zona, no usa override de entorno. Descarga registra solicitud auditada sin ruta/contenido. Aceptacion/configuracion F4/F5 y ensayo D05 real pendientes, no cierre operativo ni autorizacion F6/F7.

### Autorizacion F6 del 2026-11-25

El titular autoriza expresamente implementar y verificar F6 local/sintetico (RF-09/RF-10/RF-15) y ratifica D03/D08 y RN-06 sin cambios: pesos iguales, evaluacion departamental sin ranking ni nota compuesta, cohorte por compromiso original y denominadores que incluyen pendientes. Ejemplo ratificado: cuatro tareas, dos cerradas y una cerrada a tiempo original producen cierre50% y puntualidad original25%. Calendario manual: admin/gerente elige plan, departamento y periodo inclusivo contenido en el plan, sin scheduler ni identidades/fechas por defecto. Crear/recalcular captura lo conocido al instante; finalizar recalcula y sella, exige periodo concluido en America/Mexico_City, resumen y cohorte no vacia. Lider solo lee finales de su departamento; colaborador no accede a analitica/evaluaciones/exports.

Se autoriza avanzar antes de la aceptacion operativa F5, que sigue pendiente, y se extienden expresamente a F6 las excepciones locales D06 sin suplente y D07 soporte Angular18/61 alertas separadas hasta2026-12-24, sin renovacion automatica, bajo LUIS ANGEL VALLEJO - DESARROLLADOR. Solo loopback/local/sintetico; no red compartida, datos reales, produccion ni entradas no confiables. Pruebas de negocio solo en destinos UUID aislados, nunca seeds ni fixtures en origen. Migracion nueva aditiva bajo backup/restore aislado/upgrade/no-op, roles separados y protocolo guia05; revisiones0001..0004 inmutables. Almacenamiento privado/ClamAV reales se posponen con cargas fail-closed y sin omitir requisitos de cierre. F7 permanece bloqueado; esta autorizacion no equivale a implementacion, verificacion ni aceptacion de F6.

MVP: autenticacion, configuracion en BD, planes/objetivos, tareas/subtareas con prioridad, solicitudes/aprobaciones de fecha, evidencia, auditoria, Kanban/Timeline, analitica, exportacion interna y evaluacion. Interfaz en espanol, responsive y accesible.

Fuera de MVP: multiples empresas, SSO, aplicaciones moviles nativas, notificaciones externas, chat, registro de horas, dependencias criticas tipo Gantt, tareas recurrentes, pesos personalizados, IA predictiva, ranking de empleados y reapertura de tareas completadas. Timeline no implica un motor de planificacion automatica.

| Capacidad                                               | admin  | gerente        | lider                                                   | colaborador                               |
| ------------------------------------------------------- | ------ | -------------- | ------------------------------------------------------- | ----------------------------------------- |
| Catalogos, roles, etapas y transiciones                 | Global | No             | No                                                      | No                                        |
| Planes y objetivos                                      | Global | Global         | Lectura filtrada propia                                 | Solo contexto minimo en tarea             |
| Crear tareas, reasignar, programar, gestionar subtareas | Global | Lectura global | Su departamento                                         | No                                        |
| Mover etapa y adjuntar evidencia                        | Global | Lectura global | Su departamento                                         | Solo tareas asignadas                     |
| Completar subtarea existente                            | Global | Lectura global | Su departamento                                         | Solo tareas asignadas                     |
| Solicitar/cancelar cambio de compromiso                 | Global | Global         | Solicita en su departamento; cancela propias pendientes | No                                        |
| Aprobar/rechazar o ejecutar cambio de compromiso        | Global | Global         | No                                                      | No                                        |
| Kanban, Timeline e historial de tarea                   | Global | Global         | Su departamento                                         | Solo tareas asignadas, sin totales ajenos |
| Analitica y metricas agregadas/exportaciones            | Global | Global         | Su departamento                                         | No                                        |
| Evaluar y finalizar evaluaciones                        | Global | Global         | Lectura propia final                                    | No                                        |

`admin` es una facultad excepcional auditada, no una identidad para trabajo cotidiano. La API calcula alcance desde la identidad; ningun `department_id` enviado por el cliente concede permisos. Un colaborador ve el objetivo y plan minimos de sus tareas, pero no agregados que revelen trabajo ajeno. Recursos inexistentes o fuera de alcance devuelven 404; acciones no permitidas sobre recursos visibles devuelven 403.

### Navegacion, rutas, pantallas y proyecciones

Rutas SPA objetivo, aun no implementadas. A=admin, G=gerente, L=lider, C=colaborador; oculto significa sin enlace de menu ni precarga de datos. El servidor aplica la misma politica a URL directa y API.

| Ruta/pantalla                                                                       | A                                                               | G                                     | L                                                          | C                                                     |
| ----------------------------------------------------------------------------------- | --------------------------------------------------------------- | ------------------------------------- | ---------------------------------------------------------- | ----------------------------------------------------- |
| /login y /perfil                                                                    | Login publico; perfil propio                                    | Igual                                 | Igual                                                      | Igual                                                 |
| /planes y /planes/:id                                                               | Global; CRUD autorizado                                         | Global; CRUD autorizado               | Planes con objetivos propios; proyeccion filtrada          | Oculto; contexto minimo dentro de tarea               |
| /objetivos y /objetivos/:id                                                         | Global; crear/editar/periodos                                   | Global; crear/editar/periodos         | Lectura del departamento                                   | Oculto; contexto minimo dentro de tarea               |
| /tareas y /tareas/:id                                                               | Global; acciones operativas                                     | Lectura global y comandos de fecha    | Crear/gestionar en su departamento                         | Solo asignadas; etapa, subtarea existente y evidencia |
| /kanban y /timeline                                                                 | Global; editar segun accion                                     | Global; lectura, fecha por formulario | Departamento; mover segun arista                           | Asignadas; mover segun arista, sin editar fecha       |
| /solicitudes-fecha                                                                  | Global; decidir/cancelar                                        | Global; decidir/cancelar              | Departamento; solicitar, leer, cancelar propias pendientes | Oculto                                                |
| /analitica                                                                          | Global                                                          | Global                                | Departamento                                               | Oculto y API 403                                      |
| /evaluaciones y /evaluaciones/:id                                                   | Global; draft/final y comandos                                  | Global; draft/final y comandos        | Solo finales propias                                       | Oculto y API 403                                      |
| /administracion/departamentos y /administracion/usuarios                            | Catalogos/roles; proteger ultimo admin                          | Oculto                                | Oculto                                                     | Oculto                                                |
| /administracion/etapas y /administracion/transiciones                               | Configuracion global auditada                                   | Oculto                                | Oculto                                                     | Oculto                                                |
| /administracion/parametros, /administracion/prioridades, /administracion/horizontes | Parametros/catalogos segun RN-07                                | Oculto                                | Oculto                                                     | Oculto                                                |
| /administracion/releases y /administracion/auditoria                                | Lectura global sanitizada; sin secretos ni backups descargables | Oculto                                | Oculto                                                     | Oculto                                                |

- Lider recibe en cada plan solo objetivos de su departamento y metricas sobre ese subconjunto; un plan compartido no concede visibilidad a otros objetivos. Catalogos de responsables solo incluyen usuarios elegibles del departamento.
- Colaborador no usa listados completos de planes/objetivos: el detalle de su tarea incluye solo id/titulo/horizonte/fechas del objetivo y plan, sin descripcion gerencial, otras tareas, evaluaciones, nombres de companeros o porcentajes del objetivo/plan. Contadores Kanban y paginacion se calculan sobre sus tareas, no son metricas departamentales.
- Listados no incluyen items, conteos ni facetas ajenos; consultar un ID ajeno retorna 404 RESOURCE_NOT_FOUND. Accion prohibida sobre recurso visible: 403 FORBIDDEN. Si el modulo completo esta prohibido (analitica para C, administracion para G/L/C), retorna 403 sin consultar la existencia del ID. JWT ausente/invalido: 401 antes de datos.
- Ocultar acciones que el rol nunca puede usar. Deshabilitar solo acciones visibles temporalmente imposibles (version obsoleta, tarea cerrada, evidencia faltante), con explicacion accesible asociada, no solo tooltip o color. Foco/lector anuncian error; guards Angular no sustituyen autorizacion.
- Catalogos operativos para una sesion son proyecciones minimas de prioridades/horizontes/etapas, no acceso al panel ni a system_settings completo. Auditar descargas y denegaciones relevantes sin datos sensibles en el error.

## 3. Lenguaje del dominio y reglas

### RN-01. Plan, pertenencia y alcance

- `annual_plans` conserva su nombre tecnico y la ruta `/annual-plans` por estabilidad documental; en la UI se llama Planes. Cada plan tiene `start_date`, `due_date`, `horizon_type` y `status = draft | active | closed`; transiciones unidireccionales `draft -> active -> closed`.
- Planes y objetivos usan `horizon_type = annual | semiannual | quarterly | monthly | custom` (Anual, Semestral, Trimestral, Mensual, Personalizado). Es una clasificacion declarada: no fuerza calendario ni una cantidad fija de dias; el rango explicito siempre manda. La UI puede proponer rangos, nunca reemplazarlos silenciosamente.
- `start_date <= due_date`, extremos inclusivos; se admite un solo dia, cruces de mes/anio y planes con fechas iguales o solapadas identificados por UUID. No hay `year` obligatorio ni unicidad por anio. Una meta anual calendario se expresa, por ejemplo, con annual y 2027-01-01..2027-12-31; tambien se admite un anual movil.
- `objectives`: pertenecen a un plan y a un departamento, tienen su propio `horizon_type`, `start_date` y `due_date`, contenidos en el intervalo del plan. Su horizonte puede diferir del padre (objetivo trimestral dentro de plan anual). Una tarea hereda plan/departamento via objetivo; no se repiten en `tasks`.
- `admin` o `gerente`, como responsables de planificacion, especifican estos periodos. Cambios posteriores usan comandos `period-changes` con `reason` y `expected_version`, en draft/active; se registran en `audit_events` con antes/despues. No hay cascada de fechas a hijos ni cambios por PATCH generico.
- Contraer o desplazar un plan exige contener objetivos y periodos de evaluaciones existentes; un objetivo debe contener las fechas start_date, original_due_date y due_date de todas sus tareas. Si excluye un hijo o foto existente: 409 DEPENDENCY_CONFLICT, sin cambios. Primero se ajustan rangos en el orden valido; las fechas originales de tareas nunca se reescriben.
- Se crean objetivos y se editan titulo/descripcion en planes `draft` o `active`; se crean y ejecutan tareas solo en `active`. En `closed` no se permiten cambios operativos, incluidos evidencias y subtareas; si se necesitan correcciones, se registran como nueva decision fuera de MVP.
- Activar requiere al menos un objetivo y departamentos activos; cerrar requiere todas sus tareas completadas. No se exige que todos los objetivos tengan tareas, pero se muestran como sin datos.
- El fin del periodo no cierra automaticamente el plan ni impide registrar una entrega tardia; el cierre es un comando explicito. No se reabre un plan cerrado en MVP.
- Responsable obligatorio: usuario activo del departamento del objetivo. Trasladar un usuario exige primero resolver sus tareas abiertas; no se trasladan objetivos ni tareas con actividad entre departamentos o planes.
- No se eliminan tareas, subtareas, planes ni objetivos en MVP. Catalogos y usuarios se desactivan; nunca se rompe historia. Un titulo o descripcion se puede corregir mientras el plan este activo y la tarea no este completada; se audita.
- Una tarea completada es de solo lectura, incluidas reasignacion y nuevas evidencias. No se desactiva ni se cambia a otro rol al ultimo `admin` activo; esta proteccion tambien se verifica bajo concurrencia.

### RN-02. Fechas y puntualidad

- `start_date`, `original_due_date` y `due_date` son fechas civiles `YYYY-MM-DD`, no limitadas por anio calendario. En tareas, las tres deben estar dentro del intervalo de su objetivo, que esta contenido en su plan. `start_date <= due_date` y `start_date <= original_due_date`. La fecha real de cierre puede superar estos horizontes: debe reflejar la entrega tardia, no rechazarse ni falsearse.
- `original_due_date` se copia de `due_date` al crear tarea o subtarea y nunca cambia. `completed_at` es un instante UTC del servidor, solo presente al completar. `created_at`, `updated_at` y auditoria tambien usan UTC.
- Una entrega vence al terminar `due_date` en la zona IANA de `system_settings.organization_timezone` (RN-07). Igualdad de fecha es a tiempo. El backend usa reloj confiable; el navegador no decide resultados. Fines de semana/festivos son dias naturales en MVP.
- El cambio de compromiso usa exclusivamente la operacion `due-date-changes`, autorizada para `admin` o `gerente`, con `reason` no vacio. No se admiten fechas en un PATCH generico. `due_date` puede adelantarse o aplazarse; `original_due_date` permanece intacta. Cambios tras completar o cerrar plan: 409.
- Lider solicita desde tarea/subtarea con fecha propuesta y motivo; due_date_requests no altera la fecha ni version de tarea. Admin/gerente revisa contexto e historial y aprueba/rechaza con motivo. Aprobar verifica versiones de solicitud, tarea y subtarea y ejecuta el mismo service de due-date-changes; fecha, task_history y decision/audit_events se confirman atomicamente. Gerente tambien puede cambiar fecha directamente con motivo sin solicitud ficticia.
- Solo una solicitud pending por tarea o subtarea destino. Si el recurso cambio, aprobar devuelve 409 VERSION_CONFLICT sin modificar ni marcar aprobada; cancelar/rechazar y presentar una nueva propuesta con datos actuales. Rechazo/cancelacion no cambian fechas; lider solo cancela su propia pending, admin/gerente cualquiera visible. Estados approved/rejected/cancelled finales. Solicitante y aprobador deben ser personas distintas.
- Cambiar `start_date` requiere motivo y auditoria, no modifica `original_due_date`; no puede dejar fechas inconsistentes. No se cambia silenciosamente la programacion de subtareas.
- Para una tarea con subtareas: `task.start_date <= subtask.start_date <= subtask.original_due_date <= task.original_due_date` y `subtask.start_date <= subtask.due_date <= task.due_date`. Al reprogramar el padre, si alguna subtarea queda fuera de rango, se rechaza toda la operacion con 409; primero se reprograman las hijas o el padre segun la direccion necesaria. No hay cascada automatica.

Campos calculados de lectura, nunca editables:

| Campo                         | Formula                                                                                                                                              |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `punctuality_status`          | Con `completed_at`: `on_time` si fecha local de cierre <= `due_date`; si no `late`. Sin cierre: `overdue` si hoy local > `due_date`; si no `pending` |
| `baseline_punctuality_status` | La misma formula, comparando con `original_due_date`                                                                                                 |
| `is_overdue`                  | Sin cierre y hoy local > `due_date`, aunque la etapa sea bloqueada                                                                                   |
| `due_date_delta_days`         | `due_date - original_due_date` en dias civiles, firmado                                                                                              |
| `delay_days`                  | Maximo de 0 y diferencia entre fecha local de cierre (o hoy) y `due_date`                                                                            |
| `baseline_delay_days`         | La misma formula contra `original_due_date`                                                                                                          |

Etiquetas: `on_time` = A tiempo; `late` = Con retraso; `overdue` = Vencida; `pending` = Pendiente. `blocked` significa Bloqueada y es una clase de etapa, no un valor de puntualidad. La UI prioriza la etiqueta Bloqueada, pero conserva Vencida como indicador adicional si corresponde. Una reprogramacion puede mejorar puntualidad vigente, nunca borrar retraso original ni el historial.

### RN-03. Avance, subtareas y cierre

- `workflow_stages.kind = open | blocked | completed`. `stage_id` identifica la etapa; el nombre visible no determina semantica. Solo una etapa activa es `is_initial`; solo una es de clase `completed`. Una etapa inicial debe ser `open`.
- Sin subtareas: tarea abierta/bloqueada = 0%; completada = 100%. Con subtareas: `progress_percent = 100 * subtareas completadas / total de subtareas`.
- `subtasks.status = pending | completed`; completar fija `completed_at` del servidor. No hay reapertura ni workflow propio de subtarea en MVP. Su puntualidad sigue RN-02.
- Todas las subtareas completas producen 100%, pero no cierran automaticamente la tarea: se conserva la etapa hasta validar evidencia/motivo y mover explicitamente a `completed`. `pending_closure = true` si tiene subtareas, avance 100% y aun no esta completada.
- No se puede cerrar una tarea con subtareas pendientes, agregar subtareas a una completada ni modificar o reabrir subtareas completadas. Agregar una subtarea pendiente a una tarea abierta puede reducir el avance; el evento se audita.
- Avance de objetivo = promedio simple del avance de sus tareas. Avance de plan = promedio simple de todas sus tareas, no promedio de promedios departamentales. Departamentos y filtros usan la misma base de tareas. Sin tareas: `null`, etiqueta Sin datos, nunca 0% ni 100%.
- Redondeo a dos decimales solo para representacion; agregaciones con precision completa. `completion_rate` cuenta tareas cerradas/total y no se confunde con `progress_percent`.
- `position` ordena visualmente etapas, no pondera trabajo ni define porcentaje. Un grafo puede ramificarse, saltar o volver a etapas abiertas; por ello no se usa el indice de etapa ni `position / (cantidad - 1)` como avance. Se conserva la formula anterior y la separacion etapa/avance/puntualidad; un cambio de metrica requeriria decision normativa expresa, no un ajuste de interfaz.

### RN-04. Etapas configurables y evidencia

- Etapas globales con `code` estable, `name`, `position`, `kind`, `requires_evidence`, `requires_reason` e `is_active`. todo/in_progress/blocked/completed son ejemplos de diseno, NO seeds aprobados. F2 inicia vacio; admin define etapas y transiciones en apartados separados. Antes de tareas/evaluaciones se permite construir el catalogo por pasos, conservando unicidad y semanticas inicial/terminal; no habilita operacion hasta completar el grafo. La configuracion atomica sigue disponible en Configuracion.
- La etapa inicial no exige evidencia ni motivo: el alta entra en ella antes de que exista evidencia. Las reglas se validan sobre la etapa destino de cada transicion y no se aplican retroactivamente a tareas ya ubicadas alli.
- `workflow_transitions` define aristas permitidas y roles habilitados; la matriz de permisos y el alcance se comprueban ademas. No se permiten autoaristas ni salidas de `completed`. La secuencia visual no concede una transicion.
- Una transicion a etapa con `requires_reason` exige texto de 10 a 2000 caracteres; `requires_evidence` exige al menos un `evidence_id` valido y disponible de esa tarea. Es configurable por etapa, sin asumir que una URL externa demuestra entrega.
- El minimo estructural operativo son dos etapas activas distintas: inicial `open` y terminal `completed`, con un camino permitido hasta la terminal para cada etapa activa. No se imponen cinco etapas, nombres ni etapas intermedias; cumplir una cantidad por si sola no valida el grafo. Esta aclaracion no crea ni modifica configuracion existente.
- El selector de evidencia de una transicion enumera archivos previamente adjuntos/verificados de esa misma tarea, recorriendo todas sus paginas autorizadas; no es un campo de carga ni acepta una URL como sustituto. Si esta vacio, la UI explica que debe adjuntarse desde el detalle y mantiene el requisito obligatorio. Si la respuesta anuncia `uploads_configured=false`, informa que falta configurar almacenamiento privado y/o ClamAV y remite al operador; el flag no acredita salud/frescura del antivirus ni habilita una excepcion al cierre fail-closed.
- Evidencia: archivo privado PDF/PNG/JPEG verificado por contenido, maximo 10 MiB. Se descarga solo con autorizacion de tarea; se rechazan HTML, SVG, ejecutables, discrepancias MIME y nombres/rutas enviados para acceso al disco. El backend decide nombre de almacenamiento.
- Cambiar reglas de una etapa aplica a nuevas entradas, no invalida cierres previos; queda auditado. No se cambia `kind`, `code` ni `is_initial` despues de referenciarla. No se desactiva una etapa ocupada, la inicial ni la terminal. Reordenar no mueve tareas. No hay borrado de historia ni evidencia en MVP.

### RN-05. Auditoria y concurrencia

- Cada creacion, modificacion de campos, movimiento, reasignacion, cambio de fechas, evidencia y cierre de tarea/subtarea genera `task_history` append-only con actor, instante, motivo, evento, antes/despues y `request_id`. Subtareas incluyen `subtask_id`.
- Administracion y seguridad se registran en `audit_events`; no se fuerzan eventos de configuracion dentro de una tarea inexistente. Nunca se almacenan contrasenas, tokens o contenido binario en bitacoras.
- Mutacion de negocio e historia se confirman en una misma transaccion. Un error revierte ambas. No hay endpoint para editar/eliminar historia. El rol de aplicacion no tiene UPDATE/DELETE sobre bitacoras; esto no vuelve invulnerable a un superusuario de base de datos.
- Recursos mutables incluyen `version` entero. Comandos de actualizacion usan `expected_version`; un desfase devuelve 409 y no altera datos ni agrega eventos de exito. Se bloquean filas padre/hijas segun el comando para evitar cierres, subtareas y fechas concurrentes inconsistentes.
- Cambios de periodo de plan/objetivo van a `audit_events`; no generan task_history artificial si no cambiaron tareas. Actualizaciones del cliente preservan IDs, FK, task_history, audit_events y fotos finales mediante migraciones versionadas y protocolo de respaldo/contingencia; ver arquitectura y guia operativa. El arranque local no aplica migraciones ni seeds.

### RN-06. Medicion y evaluacion

- Los tableros muestran conteos, avance, tasa de cierre, puntualidad original/vigente, dias de retraso, bloqueos y reprogramaciones. Toda grafica muestra filtros y denominador; no oculta pendientes para inflar puntualidad.
- Conjunto de tareas `C` segun plan/departamento y rango inclusivo de `original_due_date`; sin rango, todas las tareas del plan visibles. `N = |C|`. `completion_rate = 100 * cerradas / N`; `baseline_on_time_rate = 100 * cerradas a tiempo original / N`; `on_time_rate = 100 * cerradas a tiempo vigente / N`. Si N=0, tasas y avance son `null`.
- Puntualidad usa tareas, no subtareas como unidades adicionales. Un porcentaje de avance no prueba calidad de un resultado. No hay score automatico compuesto ni penalizacion numerica oculta.
- Evaluacion por departamento, plan y periodo elegido; fechas inclusivas contenidas en start_date..due_date del plan, incluso entre anios, y sin solapamientos para el mismo departamento/plan. `status = draft | final`. Horizon_type no altera las formulas ni el denominador.
- La cohorte se fija por `original_due_date` en el periodo; cambiar `due_date` no saca tareas del denominador. Se capturan metricas y detalle por tarea en `snapshot_at` UTC al crear o recalcular el borrador. El borrador puede recalcularse con comando explicito y control de version.
- El corte representa lo conocido en `snapshot_at`, NO una reconstruccion historica al fin del periodo: una entrega tardia posterior al periodo puede aparecer completada, pero sigue tarde frente al compromiso original. La UI y los informes muestran periodo y fecha de corte por separado.
- Finalizar exige periodo concluido en zona organizacional, `summary` de 10 a 4000 caracteres y cohorte no vacia. Recalcula y sella la foto en la misma transaccion consistente; queda inmutable. Informes y evaluaciones finales leen la foto, no el estado actual. No hay reapertura o reemplazo silencioso.
- Las series mensuales usan claves YYYY-MM y recortan por el rango solicitado, no reinician ni mezclan anios. Comparaciones muestran inicio, fin y denominador de cada periodo; no normalizan periodos de diferente duracion a un score de productividad. Consultas multiplan cuentan cada task_id una sola vez.

### RN-07. Parametrizacion, no reglas arbitrarias

- `system_settings` es la fuente unica de parametros operativos; solo admin los edita por clave permitida, motivo y version. El esquema tipado/limites pertenece a codigo versionado; no se ejecuta JSON, SQL, JavaScript o expresiones guardadas. No se admiten claves libres ni CRUD destructivo.
- Claves MVP: `organization_name` (string 1..160), `organization_timezone` (zona IANA valida, oficial America/Mexico_City D01), `evidence_max_bytes` (entero 1..10485760), `export_max_rows` (entero 1..10000). Sin valores insertados por F2: 5000 era referencia, no default operativo. Admin crea las cuatro claves explicitamente. Nombre/limites cambian para nuevas operaciones al commit; cada peticion lee BD sin cache divergente. Reducir limite no elimina evidencia previa. Cuerpo HTTP tiene techo independiente.
- Zona: se elige explicitamente al instalar; `ORGANIZATION_TIMEZONE` es solo entrada inicial, no override runtime. Tras la primera tarea o evaluacion queda bloqueada para edicion ordinaria (409); correccion excepcional requiere mantenimiento, analisis historico, aprobacion y revision versionada, nunca reescribir originales/fotos. Evaluaciones guardan zona y calculation_version propias.
- Prioridades en `priorities`: admin configura nombre, orden y activo; codes estables, `normal` obligatoria/no desactivable, FK `tasks.priority_id` obligatoria. Prioridad no cambia formulas, denominadores, permisos ni puntualidad; no hay prioridad propia de subtarea. Cambiar/desactivar etiqueta no reescribe task_history ni fotos.
- `horizon_types` requiere los cinco codes RN-01 como claves estables referenciables (UUID PK, code UNIQUE/FK). No hay filas iniciales: admin puede crear explicitamente solo esos codes, nunca otros ni DELETE/renombre de code. Edita nombre/orden/disponibilidad; `custom` permanece activo. Desactivar no invalida planes/objetivos existentes: sin cambio de code se permiten correcciones de rango; fotos conservan codigo/etiqueta capturada. Configuracion vacia es incompleta, no error de migracion.
- Configuracion existente del cliente prevalece sobre seeds. Departamentos, usuarios, etapas, transiciones, prioridades, horizontes y parametros son datos de BD; roles, estados, formulas, autorizacion y contrato son codigo versionado. Paleta OCOTE no es un editor de temas en MVP.
- DSN, passwords, claves JWT, CA/rutas de secretos y credenciales de almacenamiento quedan en entorno/gestor de secretos, nunca system_settings, SPA, exports o auditoria. `release_history` contiene metadatos de despliegue, no secretos ni archivos de backup; solo herramienta operativa registra intentos, admin consulta proyeccion sanitizada.

## 4. Requisitos y aceptacion verificable

| ID / modulo                       | Criterios de aceptacion                                                                                                                                                                                                                                                                                                                                                                          |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| RF-01 Administracion              | Admin crea/desactiva departamentos y usuarios y configura etapas/transiciones; email canonico y codigos duplicados dan 409. Un colaborador recibe 403 al administrarlos. No se desactiva ni degrada de rol al ultimo admin activo, ni se desactiva un departamento con objetivos de planes no cerrados o usuarios activos                                                                        |
| RF-02 Autenticacion               | Login valido emite access token y cookie refresh; refresh rota una sola vez; reutilizarlo revoca la familia. Logout invalida la sesion; desactivar usuario o cambiar rol/contrasena invalida todas. Token vencido 401; acceso cruzado a tarea 404                                                                                                                                                |
| RF-03 Plan y objetivos            | Permite dos planes en el mismo anio y uno custom 2027-11-15..2028-02-20; objetivo con rango/horizonte propio contenido en padre. Rango invertido/fuera del padre: 422; contraccion que excluye hijos/evaluaciones: 409. Cambio de periodo requiere motivo, version y audit_events. Plan draft no acepta tareas; activar sin objetivos/cerrar con tareas abiertas: 409; closed rechaza mutaciones |
| RF-04 Tareas y subtareas          | Responsable de otro departamento da 422; tarea sin subtareas pasa de 0 a 100 al cierre; 1 de 4 subtareas da 25%; 4 de 4 da 100% y pendiente de cierre; cerrar con una pendiente da 409                                                                                                                                                                                                           |
| RF-05 Fechas                      | Con original 2027-03-10, vigente 2027-03-15 y cierre local 2027-03-12: `on_time`, `baseline_punctuality_status=late`, delta 5, retraso original 2; cambiar fecha conserva original y evento. A medianoche del dia siguiente una tarea abierta pasa a overdue sin escritura programada                                                                                                            |
| RF-06 Workflow y evidencia        | Solo transiciones configuradas; falta de motivo/evidencia requerida da 422; una etapa ocupada no se desactiva. Archivo ajeno da 404, invalido 415, demasiado grande 413. Ningun fallo mueve la tarjeta                                                                                                                                                                                           |
| RF-07 Kanban                      | Carriles por etapas activas ordenadas; se mantienen columnas vacias. Filtros de plan, departamento, responsable y puntualidad; conteos y cursor por carril. Drag/drop y alternativa por menu usan el mismo comando; 409 restaura estado y anuncia conflicto; no se persiste un orden manual de tarjetas en MVP                                                                                   |
| RF-08 Timeline                    | Mismos filtros, permisos y formulas del Kanban; grupos por departamento o responsable; barras start_date/due_date, marcador original y cierre con leyenda textual. No permite arrastrar fechas en MVP: usa formulario autorizado con motivo y confirma con respuesta API                                                                                                                         |
| RF-09 Tableros                    | Comparacion departamental y tendencias mensuales por fecha original, filtros compartidos y tabla equivalente. Fixture con 4 tareas, 2 cerradas, una a tiempo original: cierre 50%, puntualidad original 25%; sin tareas muestra Sin datos. Un lider no obtiene agregados globales                                                                                                                |
| RF-10 Evaluacion                  | Cohorte por compromiso original en el periodo elegido, incluso entre anios; fuera del plan: 422. Foto final y detalle no cambian al reprogramar/entregar despues. Solapamiento 409; final sin datos o periodo abierto 409; colaborador no accede                                                                                                                                                 |
| RF-11 Auditoria                   | Mover, reasignar, completar subtarea o cambiar fecha produce exactamente un evento de negocio correspondiente con antes/despues en la misma transaccion; fallo no produce evento exitoso. Historia ordenada por instante e id, paginada y autorizada                                                                                                                                             |
| RF-12 Experiencia y accesibilidad | Navegacion por teclado y lector, foco visible, estados vacio/carga/error/sin permisos/conflicto; sin solapamiento a 360, 768 y 1440 px, zoom 200%. Cumple contrastes de seccion 5 y reduced-motion; nunca depende solo del color                                                                                                                                                                 |
| RF-13 Parametros/catalogos        | Admin edita claves tipadas, prioridades y cinco horizontes con version/motivo/audit_events; tipo/limite invalido 422, version obsoleta 409, clave no editable 403. Dos procesos observan mismo valor tras commit; zona bloqueada tras primer uso; seeds repetidos no pisan valores; referencia a catalogo inactivo se conserva pero no se selecciona para alta                                   |
| RF-14 Solicitudes de fecha        | Lider solicita en su departamento; C recibe 403; duplicada pending 409. Aprobar por otra persona verifica versiones y contencion, preserva original y produce cambio+historia+decision atomicos; carrera con cierre/edicion da 409 sin aprobacion parcial; rechazo/cancelacion preservan fecha                                                                                                   |
| RF-15 Exportacion interna         | Solo A/G global y L propio; C 403 incluso por URL. JSON/CSV de tareas y evaluaciones finales usan filtros, proyeccion y corte autorizados; limite, formula-injection, cero filas y auditoria de exito/fallo probados; sin descarga de secretos/binarios/backups ni filtros que amplien alcance                                                                                                   |

Pruebas de borde obligatorias: anio bisiesto, cruces de anio, anual movil, rango de un dia y multiples planes solapados; objetivo fuera de plan y contraccion ante fecha original inmutable/evaluacion final; fin de dia y horario de verano; fecha adelantada/aplazada; bloqueada y vencida; 0 subtareas; denominador vacio; responsable desactivado; doble refresh; actualizaciones simultaneas; cierre concurrente con alta de subtarea; evidencia ajena; acceso directo a IDs y agregados fuera de alcance.

## 5. Identidad visual y Material Theme Custom

### Tokens normativos

La tabla es el registro canonico de valores. Los otros documentos remiten a esta seccion. F4 implementa tokens `--ocote-*` y estilos SCSS/Material; Kanban, Timeline y ECharts futuros los reutilizaran. No se duplican hexadecimales dispersos en componentes.

| Token CSS propuesto         | Nombre / rol           | Valor     | Uso                                              |
| --------------------------- | ---------------------- | --------- | ------------------------------------------------ |
| `--ocote-primary`           | Resina de Ocote        | `#B85A1E` | Acciones primarias, progreso y revision          |
| `--ocote-primary-dark`      | Resina oscura          | `#7A3810` | Hover/pressed y enlaces sobre tintes             |
| `--ocote-primary-tint`      | Resina clara           | `#FDECE0` | Seleccion y contenedores primarios               |
| `--ocote-secondary`         | Bosque de Altura       | `#2E5A44` | Rol secundario de producto                       |
| `--ocote-tertiary`          | Bosque de Altura       | `#2E5A44` | Rol terciario Material, misma familia            |
| `--ocote-accent`            | Rescoldo Dorado        | `#D98A1C` | Enfasis y comparaciones, no texto blanco pequeno |
| `--ocote-background`        | Niebla de Sierra       | `#F6F4F0` | Fondo general                                    |
| `--ocote-surface`           | Madera Clara           | `#FFFFFF` | Tablas, superficies y dialogos                   |
| `--ocote-surface-secondary` | Arena de Bosque        | `#ECE7DF` | Carriles Kanban, cabeceras secundarias           |
| `--ocote-border`            | Tronco Suave           | `#D8CFC2` | Divisores decorativos                            |
| `--ocote-text`              | Carbon de Ocote        | `#1F1A16` | Texto principal y texto sobre dorado             |
| `--ocote-text-secondary`    | Musgo Gris             | `#5C534A` | Texto secundario y bordes de controles           |
| `--ocote-success`           | Completado / a tiempo  | `#2E7D5B` | Estado favorable                                 |
| `--ocote-in-progress`       | En progreso / revision | `#B85A1E` | Estado en curso                                  |
| `--ocote-series-contrast`   | Serie de contraste     | `#2B5B84` | Serie comparativa, no redefinir exito            |
| `--ocote-warning`           | En riesgo / aplazado   | `#D98A1C` | Alerta con texto oscuro                          |
| `--ocote-danger`            | Vencido / bloqueado    | `#B83227` | Error y excepciones operativas                   |
| `--ocote-on-primary`        | Texto sobre primario   | `#FFFFFF` | Etiquetas y botones                              |
| `--ocote-on-secondary`      | Texto sobre bosque     | `#FFFFFF` | Etiquetas y botones                              |
| `--ocote-on-warning`        | Texto sobre dorado     | `#1F1A16` | Alertas y chips                                  |
| `--ocote-focus`             | Contorno de foco       | `#2B5B84` | Foco de al menos 2 px con separacion clara       |

### Mapeo SCSS de Angular Material 18.2

- Se adopta Material 3, coherente con `mat.define-theme` ya presente en el scaffold; no mezclar con APIs de paletas Material 2 ni con APIs de futuras versiones.
- F4 define [tokens](../src/_ocote-tokens.scss) y [paletas tonales completas](../src/_ocote-palettes.scss), generadas por el schematic instalado @angular/material:m3-theme18.2 con primary Resina, secondary/tertiary Bosque y neutral Musgo. Incluyen tonos, neutros, neutral-variant y error, no un solo hexadecimal.
- Configuracion conceptual: `color.theme-type = light`, `color.primary = paleta Resina`, `color.tertiary = paleta Bosque`, tipografia y densidad explicitas. Incluir `mat.core()` una sola vez y emitir los temas usados en un solo punto global.
- `secondary` es un rol de diseno; no es una opcion raiz `color.secondary` de `mat.define-theme`. Alinear secondary M3 con Bosque mediante el mapa tonal compatible y los roles de sistema/overrides admitidos en 18.2. Verificarlo en un prototipo compilable, sin depender de una opcion inexistente.
- Material calcula roles a partir de tonos; no se promete que su tono primario generado sea exactamente el hexadecimal de marca. Los tokens de marca mantienen los valores exactos y los roles efectivos/on-colors se documentaran en la matriz visual F4. Ningun override privado `--mdc-*` sin API publica.
- [styles.scss](../src/styles.scss) exporta variables CSS bajo :root, emite mat.core una vez y el tema global; conserva mapas tonales generados y tokens de marca como superficies distintas, no los sobrescribe para forzar un tono. Material, librerias y vistas no mantienen copias independientes. button-overrides/dialog-overrides publicos18.2 limitan container-shape a8px, sin variables privadas.
- Source Sans3 variable autoalojada, base16px/tablas14px, fallback sans-serif, densidad0; jerarquia compacta, sin espaciado negativo ni escalado por viewport. Licencia OFL en [Source-Sans-LICENSE.md](../public/fonts/Source-Sans-LICENSE.md); iconos Material Icons Apache2.0 en [Material-Icons-LICENSE](../public/fonts/Material-Icons-LICENSE). No solicitudes a Google Fonts en runtime.

Matriz efectiva F4 (contraste relativo sRGB):

| Pareja | Contraste | Uso |
| --- | --- | --- |
| Blanco / primary de marca #B85A1E | 4.65:1 | Marca/progreso; no sustituir tono Material |
| Blanco / primary M3 tono40 #9B4505 | 6.47:1 | Accion primaria Material |
| Blanco / secondary y tertiary M3 tono40 #3B6750 | 6.48:1 | Roles Bosque del mapa publico |
| Blanco / Bosque de marca #2E5A44 | 7.89:1 | Navegacion |
| Carbon / blanco; Musgo / Niebla | 17.25:1; 6.85:1 | Texto principal/secundario |
| Blanco / success; blanco / danger | 5.00:1; 5.96:1 | Estado con etiqueta |
| Carbon / warning; foco / blanco | 6.24:1; 7.16:1 | Alerta y contorno3px/separacion blanca2px |

La revision tecnica F4 cubre teclado/foco/dialogos, capturas360/768/1440, fuentes/iconos/imagen y zoom CSS200% sin desbordamiento de pagina. No equivale a auditoria WCAG exhaustiva, lector de pantalla ni aceptacion de negocio; limites en roadmap10.

### Aplicacion y accesibilidad

- Interfaz operativa, no landing promocional. Navegacion estable con Plan, Ejecucion, Analitica, Evaluaciones y Administracion segun permisos. Sin secciones flotantes innecesarias ni tarjetas dentro de tarjetas.
- Tablas con cabeceras semanticas, orden anunciado, paginacion, filtros etiquetados y desplazamiento horizontal contenido. Numeros alineados; originales y fechas vigentes claramente diferenciados.
- Kanban usa superficie secundaria por carril y tarjetas blancas; icono, etiqueta y fecha acompanan el color. Timeline distingue baseline con trazo/patron, actual con barra y cierre con marcador. ECharts usa etiquetas, patrones y tabla equivalente accesible.
- Series categoricas: primary, series-contrast, secondary, accent y danger, con nombres/patrones. Si el color codifica puntualidad o estado, se usa exclusivamente su token semantico; no se asigna danger a una categoria neutra.
- `open` no implica riesgo: En riesgo es una lectura de reprogramacion positiva (`due_date_delta_days > 0`) y se etiqueta Aplazada; no hay prediccion automatica de riesgo en MVP. Bloqueada y vencida usan danger, diferenciadas por icono/texto.
- ECharts resuelve variables con estilos computados y recibe colores concretos al construir/refrescar opciones; no se asume soporte de `var(...)` en canvas. Mismos tokens para CSS de Timeline y componentes del Kanban. Proveer descripcion accesible y alternativa tabular de todos los datos.
- WCAG 2.2 AA: texto normal >= 4.5:1; texto grande >= 3:1; controles/indicadores esenciales y foco >= 3:1 respecto a adyacentes. Blanco sobre primary, secondary, success y danger se verificara; dorado siempre con texto oscuro. Dorado sobre blanco y `--ocote-border` no bastan como unica frontera de un control o serie esencial: agregar borde oscuro, patron o etiqueta.
- En botones sobre primario el foco tendra separacion blanca antes del contorno azul. Estado no disponible se comunica tambien semanticamente. No se reduce opacidad de texto informativo hasta perder contraste. Tooltips no son la unica etiqueta accesible; Material Icons para acciones familiares con nombre accesible.
- Respetar `prefers-reduced-motion`; animaciones breves de transicion sin ocultar errores. Errores de formulario junto al campo y resumen enfocable. Objetivos tactiles al menos 24x24 CSS px, preferentemente 44x44 en movil.

## 6. Contrato API propuesto v1

Base `/api/v1`, JSON UTF-8, nombres `snake_case`, UUID como cadenas, instantes ISO 8601 UTC y fechas civiles separadas. Es contrato objetivo, no API existente. `Authorization: Bearer <access_token>` salvo login/refresh y comprobacion publica minima de salud. Esquemas Pydantic v2 con campos extra prohibidos, sin coerciones ambiguas de booleanos/numeros; fechas UUID y timestamps se validan desde sus representaciones JSON estandar.

`title` 1..200 caracteres, `description` hasta 10000, nombres 1..120, `reason` 10..2000, email normalizado, password 12..128 sin truncar ni recortar espacios. Campos calculados, `original_due_date`, `completed_at`, actor y timestamps son solo lectura. El esquema rechaza intentos de asignarlos.

Listados: `limit` 1..100, predeterminado 50, cursor opaco y orden estable `(created_at, id)` salvo orden de catalogo `(position, id)`; el cursor vincula filtros/orden. Respuesta `items`, `next_cursor`, `total`; `total` siempre restringido por alcance. Filtros no autorizados no amplian visibilidad. Listas Kanban usan `stage_id` y paginacion por carril. Fechas de filtro de compromiso siempre sobre `original_due_date`; ventanas Timeline filtran por solapamiento de start_date/due_date sin alterar la cohorte analitica.

### Operaciones principales

| Metodo y ruta relativa                                                                                                 | Entrada / resultado                                                                                      | Permiso                                                          |
| ---------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| POST `/auth/login`                                                                                                     | email, password; access token, perfil y cookie refresh; 200                                              | Publico limitado                                                 |
| GET `/auth/csrf`                                                                                                       | Cookie refresh valida y origen verificado; csrf_token; 200                                               | Recuperacion de CSRF tras recarga, sin emitir credenciales       |
| POST `/auth/refresh`                                                                                                   | Cookie + CSRF; token nuevo y cookie rotada; 200                                                          | Sesion valida                                                    |
| POST `/auth/logout`                                                                                                    | Cookie + CSRF; revoca familia y limpia cookie; 204                                                       | Idempotente                                                      |
| GET `/auth/me`                                                                                                         | Perfil, rol y alcance; 200                                                                               | Autenticado                                                      |
| POST `/auth/change-password`                                                                                           | current_password, new_password; revoca sesiones; 204                                                     | Usuario propio                                                   |
| GET/POST `/departments`, `/users`, `/workflow-stages`                                                                  | Lista / alta; 200 / 201                                                                                  | Admin; proyecciones operativas separadas en /catalogs            |
| PATCH `/departments/{id}`, `/users/{id}`, `/workflow-stages/{id}`                                                      | Campos autorizados + expected_version; 200                                                               | Admin                                                            |
| GET/POST `/workflow-transitions`                                                                                       | Lista / alta de from_stage_id, to_stage_id, allowed_roles; 200 / 201                                     | Admin; aristas operativas minimas por /catalogs/workflow         |
| PATCH `/workflow-transitions/{id}`                                                                                     | allowed_roles, is_active, expected_version; 200                                                          | Admin                                                            |
| POST `/workflow` | Grafo completo por code; reason y expected_version en filas existentes; 201 | Admin; configuracion atomica sin seeds ni eliminaciones |
| POST `/users/{id}/reset-password` | new_password, expected_version, reason; 204, revoca todas las sesiones | Admin; canal seguro, sin password en logs |
| GET `/catalogs/departments`, `/catalogs/assignees`, `/catalogs/workflow`, `/catalogs/priorities`, `/catalogs/horizons` | Proyecciones minimas elegibles; 200, no metadata administrativa                                          | Autenticado segun rol/alcance; C sin catalogo de personas ajenas |
| GET/PATCH `/settings/{key}`                                                                                            | value, reason, expected_version al editar; 200                                                           | Admin; RN-07, sin secretos                                       |
| GET `/settings`, `/priorities`, `/horizon-types`                                                                       | Listado administrativo; 200                                                                              | Admin                                                            |
| POST `/priorities`, `/horizon-types` | code, name, position, reason; 201 | Admin; horizontes solo cinco codes RN-01 |
| POST `/settings` | key permitida, value tipado, reason; 201 | Admin; sin claves libres ni defaults |
| POST `/priorities/reorder`, `/horizon-types/reorder` | items id/position/expected_version, reason; 200 | Admin; atomico, 409 sin cambios parciales |
| GET `/configuration-status` | Faltantes de settings/horizontes/normal/grafo y complete; workflow_error contiene codigo de validacion o null si el grafo es valido; 200 | Admin; no crea datos ni habilita F3 con grafo incompleto |
| PATCH `/priorities/{id}`, `/horizon-types/{id}`                                                                        | name, position, is_active, reason, expected_version; 200                                                 | Admin; code/id/semantica inmutables                              |
| GET `/releases`, `/releases/{id}`, `/audit-events` | Metadata sanitizada, limit 1..100/cursor UUID/next_cursor; 200 | Admin, solo lectura; sin ruta/hash/credencial de backup. /release-history es alias local |
| GET/POST `/annual-plans`                                                                                               | Lista / title, horizon_type, start_date, due_date; 200 / 201                                             | GET admin/gerente/lider filtrado; POST admin/gerente; C 403      |
| GET `/annual-plans/{id}`, `/objectives/{id}`                                                                           | Detalle filtrado; 200                                                                                    | Admin/gerente o lider propio; C sin acceso al modulo (403)       |
| PATCH `/annual-plans/{id}`                                                                                             | title, expected_version; 200                                                                             | Admin o gerente                                                  |
| POST `/annual-plans/{id}/period-changes`                                                                               | horizon_type, start_date, due_date, reason, expected_version; 200                                        | Admin o gerente                                                  |
| POST `/annual-plans/{id}/status-changes`                                                                               | status, expected_version; 200                                                                            | Admin o gerente                                                  |
| GET/POST `/objectives`                                                                                                 | Lista / annual_plan_id, department_id, title, description, horizon_type, start_date, due_date; 200 / 201 | GET admin/gerente/lider propio; POST admin/gerente; C 403        |
| PATCH `/objectives/{id}`                                                                                               | title, description, expected_version; 200                                                                | Admin o gerente                                                  |
| POST `/objectives/{id}/period-changes`                                                                                 | horizon_type, start_date, due_date, reason, expected_version; 200                                        | Admin o gerente                                                  |
| GET/POST `/tasks`                                                                                                      | Lista / alta de tarea; 200 / 201                                                                         | Alcance / admin o lider                                          |
| GET/PATCH `/tasks/{id}`                                                                                                | Detalle / title, description, priority_id, expected_version; 200                                         | Alcance / admin o lider                                          |
| POST `/tasks/{id}/assignments`                                                                                         | assignee_id, reason, expected_version; 200                                                               | Admin o lider                                                    |
| POST `/tasks/{id}/stage-transitions`                                                                                   | to_stage_id, reason opcional, evidence_ids, expected_version; 200                                        | Admin, lider o asignado segun arista                             |
| POST `/tasks/{id}/due-date-changes`                                                                                    | due_date, reason, expected_version; 200                                                                  | Admin o gerente                                                  |
| POST `/tasks/{id}/schedule-changes`                                                                                    | start_date, reason, expected_version; 200                                                                | Admin o lider                                                    |
| GET/POST `/tasks/{id}/subtasks`                                                                                        | Lista / title, start_date, due_date, expected_version del padre; 200 / 201                               | Alcance / admin o lider                                          |
| PATCH `/subtasks/{id}`                                                                                                 | title, expected_version, expected_task_version; 200                                                      | Admin o lider                                                    |
| POST `/subtasks/{id}/completion`                                                                                       | expected_version, expected_task_version; 200                                                             | Admin, lider o asignado                                          |
| POST `/subtasks/{id}/due-date-changes`                                                                                 | due_date, reason, expected_version, expected_task_version; 200                                           | Admin o gerente                                                  |
| POST `/subtasks/{id}/schedule-changes`                                                                                 | start_date, reason, expected_version, expected_task_version; 200                                         | Admin o lider                                                    |
| POST `/tasks/{id}/due-date-requests`                                                                                   | proposed_due_date, reason, expected_task_version; 201                                                    | Admin/gerente/lider propio                                       |
| POST `/subtasks/{id}/due-date-requests`                                                                                | Igual + expected_subtask_version; 201                                                                    | Admin/gerente/lider propio                                       |
| GET `/due-date-requests`, `/due-date-requests/{id}`                                                                    | Solicitudes/detalle segun alcance; 200                                                                   | Admin/gerente global; lider departamento; C 403                  |
| POST `/due-date-requests/{id}/approve`, `/due-date-requests/{id}/reject`                                               | reason, expected_version de solicitud; approve verifica versiones capturadas de destino; 200             | Admin/gerente; approve nunca solicitante                         |
| POST `/due-date-requests/{id}/cancel`                                                                                  | reason, expected_version; 200                                                                            | Solicitante lider propio o admin/gerente                         |
| POST `/tasks/{id}/evidence`                                                                                            | multipart file, expected_version del padre; 201                                                          | Admin, lider o asignado                                          |
| GET `/tasks/{id}/evidence`, `/evidence/{id}/content`                                                                   | Metadatos / descarga protegida; 200                                                                      | Mismo alcance de tarea                                           |
| GET `/tasks/{id}/history`                                                                                              | Eventos paginados; 200                                                                                   | Mismo alcance de tarea                                           |
| GET `/analytics/summary`, `/analytics/series`                                                                          | plan, departamento, responsable, periodo; 200                                                            | Admin/gerente global, lider departamento; C 403                  |
| GET/POST `/evaluations`                                                                                                | Lista / plan, departamento, periodo; 200 / 201                                                           | Admin o gerente; lider solo finales propias                      |
| GET `/evaluations/{id}`                                                                                                | Foto, items y summary; 200                                                                               | Igual alcance de evaluaciones                                    |
| POST `/evaluations/{id}/recalculate`                                                                                   | expected_version; 200                                                                                    | Admin o gerente, solo draft                                      |
| POST `/evaluations/{id}/finalize`                                                                                      | summary, expected_version; 200                                                                           | Admin o gerente, solo draft                                      |
| POST `/exports/tasks`                                                                                                  | format json/csv y filtros tipados; 200 archivo, 413 exceso de limite                                     | Admin/gerente global, lider departamento; C 403                  |
| POST `/exports/evaluations/{id}`                                                                                       | format json/csv; 200 archivo desde foto final                                                            | Igual alcance de lectura de evaluaciones; C 403                  |

No se exponen DELETE de dominio en v1. Los POST de comandos no son automaticamente idempotentes: clientes no reintentan a ciegas; tras respuesta perdida consultan recurso/version/historial. El control de version evita duplicar mutaciones del mismo recurso. Logout es la excepcion idempotente explicita.

Los campos `position` de catalogos, etapas y reordenamientos son enteros estrictos entre 0 y 2147483647, compatibles con INTEGER PostgreSQL. Strings, booleanos, fracciones y valores fuera de rango devuelven 422 antes de escribir; no se truncan ni convierten ambiguamente. Las posiciones repetidas se rechazan conforme al contrato de cada comando.

En formularios cuyo comando admite `reason`, el motivo justifica la operacion actual: comienza vacio y no se precarga desde la creacion ni desde historia/auditoria. Se valida tras quitar espacios exteriores (10..2000 caracteres) y se envia separado de la informacion historica de solo lectura. Los demas datos vigentes si se conservan al editar. Un 409 mantiene los valores, bloquea el reenvio y exige descarte/recarga explicitos; una recarga secundaria no elimina ese bloqueo. No se agrega `reason` a DTO que no lo admiten ni se normalizan contrasenas.

Tablas F4/F5: administracion, planes, objetivos, tareas, solicitudes, subtareas y tabla de Timeline presentan cinco filas por defecto y selector 5/10/20/50. Es estado local de interfaz, no un parametro ni dato de negocio insertado en BD. Cada consulta envia el `limit` elegido y conserva filtros; cambiar tamano/filtros reinicia cursores. Navegacion primera/anterior/siguiente con historial local de cursores y numero de pagina, sin inventar total ni ultima pagina. Los controles se deshabilitan durante carga, tienen etiquetas/tooltips y anuncio de pagina para tecnologias de asistencia; se adaptan a 360px CSS y conservan scroll interno de tablas anchas. Paginar subtareas no modifica tarea, version ni avance; Timeline conserva tabla y grafico sobre la misma pagina. Selectores/reordenamientos siguen recorriendo catalogos completos autorizados mediante paginas de hasta 100; no se limitan a cinco opciones. Kanban conserva sus carriles y limite 25; historia y evidencia siguen siendo listas con su paginacion existente, no tablas nuevas.

Etapas crea exclusivamente registros mediante POST `/workflow-stages`; Transiciones usa POST `/workflow-transitions`. Sin tareas ni evaluaciones, las altas/ediciones administrativas pueden dejar temporalmente el grafo incompleto: inicial abierta activa sin requisitos, a lo sumo una inicial/terminal activa, extremos/roles validos y restricciones de BD siempre vigentes. `/configuration-status` informa `workflow_valid=false` y la configuracion operativa falla cerrada hasta tener inicial, terminal y camino a terminal para cada etapa activa. Tras el primer uso no se permite dejar un grafo invalido; se prepara un cambio completo mediante la configuracion atomica existente. POST `/workflow` sigue exigiendo grafo completo y versionado, accesible solo desde Configuracion; nunca se mezcla en los modales de Etapas/Transiciones. No se crean filas ni requisitos por defecto.

Altas de catalogo: departamento recibe `code`, `name`; usuario recibe `email`, `display_name`, `password`, `role`, `department_id` nullable segun rol; etapa recibe `code`, `name`, `position`, `kind`, `is_initial`, `requires_evidence`, `requires_reason`. Banderas omitidas usan defaults documentados y no se permite cambiar identificadores estructurales mediante PATCH. En usuarios, PATCH admite `display_name`, `role`, `department_id`, `is_active` y `expected_version`, nunca password_hash/token_version; provision de password solo en alta y cambio por endpoint especifico. Cambiar rol/alcance revoca sesiones.

CRUD /departments, /users, /workflow-stages y /workflow-transitions es administrativo; la lectura operativa minima se separa en /catalogs, no abre esos CRUD a todos. Respuestas administrativas devuelven id/timestamps/version y campos permitidos, nunca password/hash, token_version o sesion. Assignees para lider: solo id/display_name/departamento elegibles; C solo identidad propia. /catalogs/departments para C no enumera otros departamentos. GET /auth/me incluye identidad, role, department_id y permisos efectivos.

Alta de tarea F3 acepta priority_id activo opcional: omitirlo resuelve normal obligatorio; detalle devuelve id/code/name y version de prioridad. PATCH no admite null ni altera prioridad de subtareas. Cambios de catalogo/setting incluyen reason; reordenamiento atomico con items id/position/expected_version (POST /priorities/reorder o /horizon-types/reorder), admin y lock global, sin renumeracion silenciosa. F2 permite altas explicitas de los cinco horizontes y cuatro claves settings tipadas, no otros codes/claves. Instalacion vacia no habilita operaciones F3.

Solicitudes: respuesta contiene destino, propuesta/fecha previa, versiones capturadas, solicitante, estado y decision segun arquitectura; id/version propios. Aprobar devuelve request y task (y subtask si procede) actualizados; rechazar/cancelar solo request. Consultar tras respuesta perdida antes de reintentar. Exportaciones no son API de integracion: corte, limites, CSV seguro, cabeceras, auditoria y exclusiones normativas en seccion 6 de guia de entrega.

### Precisiones F6 Implementadas

El contrato F6 siguiente esta implementado localmente y prevalece sobre defaults genericos de la propuesta inicial. F6 completa19 tablas de dominio/20 contando Alembic: agrega evaluations y evaluation_items a las18 totales de F5; no una sola tabla. Autorizacion adicional explicita: CREATE temporal solo al migrador en ocoteAppDatabase para instalar btree_gist via Alembic, revocado al acabar. No elevacion de runtime ni DDL manual de tablas. [Evidencia F6](03-estado-actual-y-roadmap.md#17-analitica-evaluaciones-y-exports-f6-local-2026-11-25).

- Analytics recibe annual_plan_id/department_id/assignee_id opcionales, status=open/blocked/completed, punctuality_status vigente y period_start/period_end civiles, ambos o ninguno y ordenados. Cohorte por original_due_date inclusiva y alcance antes de agregar. Sin datos: conteos0/tasas y promedios null; RN-03/RN-06 sin redondeo intermedio ni promedios de tasas redondeadas.
- Summary devuelve metrics globales autorizadas y departamentos en items/next_cursor UUID ascendente; series devuelve todos los puntos mensuales en series y pagina equivalente en items/next_cursor YYYY-MM. limit predeterminado5/rango1..100, sin total ficticio. Respuestas con snapshot_at UTC, organization_timezone, calculation_version=1.0, filters efectivos y scope. Cada peticion tiene corte propio, no atomicidad entre dos peticiones HTTP. Cohorte maxima10000 tareas/serie maxima1200 meses:413 COHORT_TOO_LARGE sin truncar.
- Evaluations lista/detalle limit5/rango1..100 y cursor UUID; filtros plan/departamento/status. Alta exige los cuatro campos explicitos. Recalcular y finalizar requieren expected_version; finalizar exige summary10..4000, periodo concluido en zona BD y cohorte no vacia, y recalcula/sella atomicamente. can_finalize/finalization_reason son indicaciones del servidor, no permisos ni garantia frente a cambios concurrentes. Draft no es dinamico: recalculo explicito. No DELETE/reapertura; final/foto inmutables y periodos no solapados por plan/departamento, incluso borradores. Lider solo finales propias; colaborador403.
- Exports exige format=json/csv y filtros tipados (tareas) o ID final (evaluacion). Limite BD export_max_rows1..10000 con lectura+1 y maximo16MiB materializado antes de headers,413 EXPORT_TOO_LARGE sin recortar; frecuencia10/cuenta/min y50/cliente/min por proceso,429/Retry-After60. Auditoria independiente export_requested/prepared/failed/denied sin contenido; auditoria fallida bloquea preparacion y una desconexion detectada agrega fallo sin fingir entrega. CSV UTF-8/CRLF/RFC4180 con contexto, evaluation_id/conclusion/metrics congelados cuando aplica; cadenas de formula neutralizadas. Snapshot consistente REPEATABLE READ y transaccion cerrada antes de transportar; sin Bearer en URL ni archivo publico.
- Analitica, lista de evaluaciones y tabla de items reutilizan cinco filas iniciales/5/10/20/50/primera-anterior-siguiente de F4/F5; filtros/tamano reinician cursores. ECharts usa tokens OCOTE y tablas equivalentes, no porcentajes por etapa ni otra formula. Calendario manual y evaluador real de cada operacion; no defaults, scheduler, ranking o score. F5 operativo/almacenamiento/ClamAV real y F7 siguen pendientes.

### Ejemplos normativos

Alta de plan personalizado (POST `/annual-plans`); la respuesta 201 incluye estos campos, UUID, status=draft, timestamps y version=1:

```json
{
  "title": "Cierre e inicio de operacion",
  "horizon_type": "custom",
  "start_date": "2027-11-15",
  "due_date": "2028-02-20"
}
```

Alta de objetivo contenido en ese plan (POST `/objectives`); los UUID son ilustrativos:

```json
{
  "annual_plan_id": "77777777-7777-4777-8777-777777777777",
  "department_id": "55555555-5555-4555-8555-555555555555",
  "title": "Conciliar cierre de diciembre",
  "description": "Validacion operativa del periodo",
  "horizon_type": "monthly",
  "start_date": "2027-12-01",
  "due_date": "2027-12-31"
}
```

Cambio explicito de periodo de objetivo (POST `/objectives/{id}/period-changes`); devuelve recurso completo con version incrementada y evento auditado, sin mover tareas:

```json
{
  "horizon_type": "custom",
  "start_date": "2027-12-01",
  "due_date": "2028-01-15",
  "reason": "Ampliar ventana operativa para conciliacion de cierre",
  "expected_version": 1
}
```

Plan/objetivo sin alguno de los tres campos temporales, enum desconocido o rango invalido devuelven 422 VALIDATION_ERROR. No se acepta un year aislado como sustituto de fechas; no hay clientes desplegados de ese contrato anterior. Si existiera una instalacion legacy, se aplicaria la transicion expand/backfill/contract de arquitectura, nunca conversion implicita destructiva.

Alta de tarea en otro objetivo cuyo intervalo contiene marzo de 2027, no el objetivo de diciembre anterior; el servidor asigna etapa inicial y copia compromiso original:

```json
{
  "objective_id": "11111111-1111-4111-8111-111111111111",
  "title": "Conciliar inventario de marzo",
  "description": "Conciliacion y validacion departamental",
  "assignee_id": "22222222-2222-4222-8222-222222222222",
  "start_date": "2027-03-01",
  "due_date": "2027-03-10"
}
```

Respuesta 201 (extracto del recurso; el detalle completo tambien incluye objetivo y timestamps):

```json
{
  "id": "33333333-3333-4333-8333-333333333333",
  "stage_id": "44444444-4444-4444-8444-444444444444",
  "priority": {
    "id": "88888888-8888-4888-8888-888888888888",
    "code": "normal",
    "name": "Normal",
    "version": 1
  },
  "original_due_date": "2027-03-10",
  "due_date": "2027-03-10",
  "completed_at": null,
  "progress_percent": 0,
  "punctuality_status": "pending",
  "baseline_punctuality_status": "pending",
  "is_overdue": false,
  "pending_closure": false,
  "due_date_delta_days": 0,
  "delay_days": 0,
  "baseline_delay_days": 0,
  "version": 1
}
```

Cambio de compromiso (POST `/tasks/{id}/due-date-changes`):

```json
{
  "due_date": "2027-03-15",
  "reason": "Proveedor entregara conciliacion el siguiente lunes",
  "expected_version": 1
}
```

Devuelve el recurso actualizado con `version=2`, fecha original intacta y evento `due_date_changed`. En operaciones de subtarea se devuelve `{ "subtask": {...}, "task": {...} }` para sincronizar versiones y avance; la creacion usa 201. Comandos de tarea devuelven la tarea; alta de evidencia devuelve `{ "evidence": {...}, "task": {...} }` con 201. Las respuestas GET no incrementan versiones.

Login 200 (el refresh token NO aparece en JSON):

```json
{
  "access_token": "<jwt-access>",
  "token_type": "bearer",
  "expires_in": 600,
  "csrf_token": "<valor-csrf-no-autenticante>",
  "user": {
    "id": "22222222-2222-4222-8222-222222222222",
    "role": "lider",
    "department_id": "55555555-5555-4555-8555-555555555555"
  }
}
```

Refresh devuelve el mismo contrato, `user` actualizado y CSRF vigente ligado a familia/expiracion; rotar cookie no obliga cambiar el valor CSRF. Evaluacion F6 recibe `annual_plan_id`, `department_id`, `period_start`, `period_end`; respuesta 201 incluye `status=draft`, `snapshot_at`, `metrics`, `items`, `version`. Analitica devuelve `generated_at`, `organization_timezone`, filtros efectivos, `task_count`, `completed_count`, `baseline_on_time_count`, tasas y avance; series devuelve `items` por mes/departamento con los mismos denominadores. Sin datos conserva conteos0/porcentajes null; no implementado por F2.

### Errores uniformes

Todas las respuestas de error de API usan `application/problem+json` con `type`, `title`, `status`, `code`, `detail`, `instance`, `request_id` y `errors` opcional; sin stack traces. Adaptar tambien errores de validacion de FastAPI y limites del proxy. `WWW-Authenticate: Bearer` en 401.

```json
{
  "type": "urn:ocote:problem:version-conflict",
  "title": "Conflicto de version",
  "status": 409,
  "code": "VERSION_CONFLICT",
  "detail": "La tarea cambio; recarga antes de continuar.",
  "instance": "/api/v1/tasks/33333333-3333-4333-8333-333333333333/stage-transitions",
  "request_id": "66666666-6666-4666-8666-666666666666"
}
```

| HTTP      | Codigos estables previstos                                                                                                | Tratamiento                                                                  |
| --------- | ------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| 400       | `INVALID_CURSOR`, `INVALID_FILTER`                                                                                        | Corregir peticion                                                            |
| 401       | `INVALID_CREDENTIALS`, `TOKEN_EXPIRED`, `SESSION_REVOKED`, `REFRESH_REUSED`                                               | Login generico sin enumerar cuentas; reiniciar sesion cuando aplique         |
| 403       | `FORBIDDEN`, `CSRF_FAILED`                                                                                                | No conceder accion                                                           |
| 404       | `RESOURCE_NOT_FOUND`                                                                                                      | Inexistente o fuera de alcance                                               |
| 409       | `VERSION_CONFLICT`, `DUPLICATE_RESOURCE`, `INVALID_TRANSITION`, `PLAN_LOCKED`, `DEPENDENCY_CONFLICT`, `EVALUATION_LOCKED` | Refrescar o resolver conflicto; no reintento automatico                      |
| 413 / 415 | `FILE_TOO_LARGE`, `EXPORT_TOO_LARGE` / `UNSUPPORTED_MEDIA_TYPE`                                                           | Rechazar evidencia excesiva/invalida o exportacion sobre limite, sin truncar |
| 422       | `VALIDATION_ERROR`, `EVIDENCE_REQUIRED`, `REASON_REQUIRED`                                                                | errors con field y message; no eco de secretos                               |
| 429       | `RATE_LIMITED`                                                                                                            | Retry-After y espera controlada                                              |
| 500 / 503 | `INTERNAL_ERROR` / `SERVICE_UNAVAILABLE`                                                                                  | Mensaje seguro y request_id para soporte                                     |

## 7. Condicion de cierre documental

El comportamiento del MVP, sus criterios de prueba y sus limites estan especificados. El cierre documental no certifica implementacion, accesibilidad real ni seguridad operativa. Solo se abre una fase al satisfacer las confirmaciones D01-D08 que le correspondan y la Definition of Done de su predecesora.

## 8. Evolucion empresarial propuesta

Esta seccion amplia el producto, no reinterpreta actas historicas ni modifica el MVP instalado. RF-01..RF-15, RN-01..RN-07, D01..D08 y F0..F7 conservan identidad. Las restricciones historicas de integraciones/secrets/CLI describen F1-F6; su sustitucion exige la fase futura correspondiente y migracion autorizada. Prevalecen las invariantes del nucleo sobre cualquier extension. [Modelo proyectado](02-arquitectura.md#8-arquitectura-empresarial-proyectada), [puertas por fase](03-estado-actual-y-roadmap.md#18-evolucion-empresarial-documental) y [entrega futura](05-paquetizacion-instalacion-y-actualizaciones.md#9-entrega-empresarial-sin-archivos-operativos) completan estos contratos. No se afirma paridad certificada con otros productos ni multitenencia.

### Decisiones D09 a D16

Decisiones de diseno propuestas para aprobacion de implementacion por fase; no permisos operativos ni excepciones a D01..D08.

| ID | Contrato futuro | Puerta |
| --- | --- | --- |
| D09 | Configuracion Total en BD tras conectar; bootstrap externo minimo de conexion/sellado, generado por instalador, no .env operativo | F7, RN-08/RN-09 |
| D10 | Boveda AES-256-GCM por envoltura; raiz fuera de BD, secretos write-only, rotacion y recuperacion ensayadas | F7; extensiones F8/F11 |
| D11 | Conectores tipados, outbox transaccional y workers sin DDL; egress/SSRF, idempotencia y auditoria antes de habilitar red | F8/F10/F11 |
| D12 | SSO y API de servicio no son usuarios con tokens humanos; autorizacion servidor, minimo privilegio y emergencia local | F11 |
| D13 | Extensibilidad mediante tipos/operadores permitidos; ningun SQL, Python, JS, plantilla activa o formula arbitraria en BD | F8/F9/F10 |
| D14 | Instalador/supervisor separado de API runtime; acciones privilegiadas por capacidades acotadas, paquete firmado y protocolo de release vigente | F7/F12 |
| D15 | Calendarios, conectores, recurrencia e impedimentos no cambian automaticamente avance, etapa, originales o fotos RN-06 | F9/F10/F11 |
| D16 | Secuencia F7 -> F8 -> F9 -> F10 -> F11 -> F12, autorizacion expresa y evidencia por fase; sin renovacion de D06/D07 | Todas; roadmap18 |

### Requerimientos RF-16 a RF-35

Los criterios siguientes son obligaciones de aceptacion futuras, no funcionalidades existentes. La fase indica primera entrega; RF-35 se completa incrementalmente.

| ID | Capacidad y criterio discriminante | Fase / reglas |
| --- | --- | --- |
| RF-16 | Asistente primer arranque local/PG externo: prueba ambos roles/TLS, migra con lock/backup y crea exactamente primer admin sin datos demo | F7; RN-08/RN-20 |
| RF-17 | Configuracion funcional/seguridad/flags/branding desde UI, validacion tipada, version y recarga entre procesos sin .env ni reinicio manual | F7 base/F8 centro; RN-09 |
| RF-18 | Secretos cifrados en BD, GET nunca devuelve valor/ciphertext, reemplazo y rotacion comprobados con restore aislado | F7; RN-08 |
| RF-19 | Almacen privado local/S3/Azure con prueba aislada y conservacion de evidencias existentes al cambiar proveedor | F7 configura adaptador local F5; F8 proveedores/centro; RN-10/RN-20 |
| RF-20 | ClamAV TCP/socket/contenedor: firmas frescas, limites/timeout y error desconocido cierran carga; prueba sintetica identificada | F7 configura ClamAV F5; F8 modos/centro; RN-10 |
| RF-21 | SMTP/HTTP transaccional, TLS verificado, cuotas y prueba auditada sin informacion de negocio | F10; RN-10/RN-18 |
| RF-22 | Teams/Slack/Telegram/Discord/Google Chat global/departamental; prueba y eventos solo sobre alcance aprobado | F10; RN-10/RN-18 |
| RF-23 | GitHub/GitLab/Bitbucket: vinculos verificados de commits/ramas/PR-MR; webhook firmado no completa tarea ni subtarea | F11; RN-10/RN-11 |
| RF-24 | OIDC/SAML2/LDAP-AD con mapeo validado/JIT, sin auto-admin y con acceso local de emergencia probado | F11; RN-12 |
| RF-25 | API keys con scopes/expiracion/revocacion y webhooks firmados, entregas paginadas/reintentos sin efectos duplicados | F11; RN-11 |
| RF-26 | Feeds privados iCal firmados/revocables y sincronizacion CalDAV/Outlook/Google, lectura de fechas autorizadas sin escritura implicita | F10 feeds/F11 sync; RN-13 |
| RF-27 | Calendarios laborales/festivos por organizacion/departamento; alertas habiles distinguibles de puntualidad civil | F9; RN-13 |
| RF-28 | Dependencias aciclicas y registro formal de impedimentos; carrera A->B/B->A no crea ciclo ni modifica progreso | F9; RN-14 |
| RF-29 | Plantillas/recurrencia empresariales sin seeds; preview y generacion idempotente respetan periodos/permisos | F9; RN-15 |
| RF-30 | Campos tipados/etiquetas, requisitos por etapa/departamento, consultas con alcance y sin DDL del cliente | F9; RN-16 |
| RF-31 | Comentarios/menciones y revisiones/anulaciones trazables; no revelar destinatarios ni evidencias fuera de alcance | F9; RN-17 |
| RF-32 | Bandeja in-app y reglas multicanal limitadas, quiet hours y deduplicacion; fallo externo no revierte dominio | F10; RN-18 |
| RF-33 | Busqueda unificada/facetas y vistas guardadas personales/departamentales sin conteos ajenos | F9; RN-18 |
| RF-34 | CSV/XLSX dry-run sin escritura de dominio y commit atomico; CSV/XLSX/PDF ejecutivos desde foto sellada y limites | F12; RN-19 |
| RF-35 | Consola admin de salud/releases/backup/retencion/actualizacion con agente separado, restore aislado y sin shell remoto | F7 base/F12 consola; RN-20 |

### Reglas RN-08 a RN-20

#### RN-08. Conexion minima y boveda

Solo quedan fuera de PostgreSQL el localizador/credenciales de conexion necesarias para alcanzarlo y la referencia/raiz MASTER_ENCRYPTION_KEY de256 bits generada por CSPRNG del instalador en almacen SO/TPM cuando exista. Credenciales runtime y migrador se sellan separadas; API no recibe las del migrador. La raiz no se guarda en la misma BD, imagen, manifest publico ni backup de datos. No hay password maestra predeterminada. Se respaldan referencias y material de recuperacion por canal independiente con doble custodia. Sin raiz/BD valida: mantenimiento y503, sin regenerar claves ni restablecer secretos automaticamente.

Tras conectar, configuracion funcional/visual/seguridad/limites/modulos, almacenamiento, antivirus, correo, mensajeria, SSO e integraciones vive en tablas. Llaves privadas JWT/TLS y credenciales de proveedores se cifran; certificados CA publicos y sus huellas se guardan en BD salvo CA necesaria para la propia conexion inicial, incluida en el bootstrap sellado. No poner todo en system_settings ni guardar secretos como JSON libre. Archivos binarios, evidencia/backups y materializaciones de certificados gestionadas por el servicio no son archivos de configuracion editables; cero archivos sueltos significa cero edicion operativa manual, no ausencia fisica de archivos.

Cada secreto usa AEAD AES-256-GCM con nonce unico por clave, tag128 bits y AAD que liga instancia/proposito/UUID/version. Rotar con nueva version, nunca reutilizar nonce ni aceptar tag invalido. La UI envia secreto solo en alta/reemplazo por HTTPS: GET devuelve secret_configured, rotated_at y version, nunca texto, ciphertext, longitud, nonce, tag ni hash utilizable. Omitir conserva; cadena vacia no borra; desvincular exige comando explicito y verificar dependencias. API keys y tokens de feeds verificables se almacenan por hash/HMAC, no reversiblemente; secretos necesarios para firmar/llamar proveedores si usan la boveda. Auditoria no contiene valores anteriores/nuevos secretos.

#### RN-09. Parametrizacion segura y recarga

Registry de claves/tipos/rangos/dependencias versionado en codigo; valores y revisiones en BD. Roles, autorizacion, formulas RN-03/RN-06, inmutabilidad original, fail-closed y techos duros no son configurables. Configuracion de seguridad puede endurecer dentro de limites homologados, no apagar CSRF/Secure/Web Locks/auditoria/escaneo ni elevar privilegios. Password futura: minimo configurable12..64, maximo128 sin truncar/recortar; prohibir comprometidas y admitir gestores, complejidad opcional sin sustituir longitud. Access60..600s, refresh absoluto1h..7dias, umbral de intentos3..10/ventana1..15min y bloqueo1..60min con proteccion anti-DoS. Cambios que acorten/revoquen se aplican tambien a sesiones vigentes; no alargan familias existentes. Son rangos de diseno por homologar, no cambios de parametros actuales.

Paginacion permitida es subconjunto explicito de5/10/20/50, inicial5 debe permanecer; API techo100. Limites import/export no superan techos de release; configuracion ausente bloquea accion, no siembra defaults. Flags solo habilitan codigo instalado/autorizado. Desactivar subtareas impide nuevas, conserva existentes y RN-03/cierre; desactivar solicitudes impide nuevas, no resolver pendientes; comentarios conservan historia. Dependencias activas/requisitos de evidencia no se eluden al apagar modulo: resolver o rechazar desactivacion con409. Cambios multi-clave atomicos, reason/expected_version, revision global y audit_events en la misma transaccion; lectores no mezclan revisiones. Invalidez rechaza todo con422/409; auditoria fallida revierte cambio. Recarga automatica por revision al inicio de cada peticion/job y aviso entre procesos, sin confiar solo en cache/NOTIFY; no reinicio manual. Cambio de origen/TLS/BD usa transicion supervisada y mantenimiento, no hot-swap de una transaccion en curso.

Branding conserva identidad y semantica OCOTE: nombre1..120, bienvenida/pie texto plano hasta500 cada uno, logotipo PNG/JPEG privado escaneado y recodificado hasta1MiB; no SVG/HTML/CSS arbitrario ni URL remota. Ajustes de tokens permitidos se validan en parejas normal/hover/foco/error:4.5:1 texto normal,3:1 grande/controles, teclado/zoom; rechazar tema invalido, vista previa1280/360 antes de activar. No permitir colores institucionales que cambien significado de puntualidad ni prometer homologacion AA solo por contraste numerico.

#### RN-10. Conectores y pruebas

Solo admin configura/activa/prueba. Cada conector tiene proveedor/tipo permitido, alcance organization o un department_id, estado draft/inactive/active, version y revision probada; salud untested/healthy/degraded/failed es independiente. Probar no activa. Activar exige prueba satisfactoria de esa version en ultimos10min, capacidad instalada y dependencias sanas; se revalida durante uso. Cambiar endpoint/secreto/alcance invalida prueba y exige reactivacion. Herencia departamental explicita: usar global, sustituir o deshabilitar; nunca sumar envios ocultamente.

SSRF: HTTPS/TLS/hostname/CA verificados; rechazar userinfo, fragmentos, redirects, metadatos cloud y destinos no permitidos. Resolver y comprobar IP en prueba y en cada intento, proteger rebinding/IPv4/IPv6; redes privadas solo para endpoints empresariales aprobados por tipo/destino exacto (LDAP, S3, ClamAV, SMTP), no un proxy HTTP generico. Timeouts/cuerpos/egress acotados, sin scripts/headers arbitrarios. Pruebas requieren permiso, rate limit, auditoria y datos sinteticos rotulados; no contenido de tareas, credenciales ni identidad real del operador en mensajes. Prueba de almacenamiento solo crea/lee/hash/borra objeto UUID bajo prefijo tecnico exclusivo; nunca borra evidencia publicada. Prueba antivirus usa patron de prueba aprobado en cuarentena aislada, no malware real; demostrar respuesta expected-detection y escaneo limpio/frescura ademas de conectividad.

#### RN-11. Identidades tecnicas y webhooks

API keys de entropia minima256 bits, prefijo identificador publico y hash/HMAC con pepper protegido; mostrar valor completo exactamente una vez al crear/rotar. Scopes allowlist por recurso/accion, department_ids limitados y expiracion1..90dias obligatoria; IP/CIDR opcional no sustituye autenticacion. Solo admin crea/revoca (revocacion un clic confirmada), cada solicitud verifica estado/fecha/scopes/alcance vigentes. Sin login/refresh, administracion, secretos, backup, evidencia binaria o evaluacion finalizable por key en primera entrega. Escritura inicial solo crear/editar metadatos de tareas con permiso equivalente admin/lider acotado: mismos comandos/version/historia, actor tecnico distinguible; no simular usuario humano ni mover/cerrar/reprogramar automaticamente.

Webhook saliente: HMAC-SHA256 del timestamp y bytes exactos del cuerpo, key_id/event_id/attempt_id/version, ventana de verificacion5min, secreto write-only rotatorio. At-least-once, no promesa exactly-once; receptor deduplica event_id, un retry conserva event_id y cambia intento/firma. Backoff configurable base5..300s,max300..86400s,max_attempts1..10,jitter; timeout1..30s. Solo408/429/5xx/transporte reintentables, respetar Retry-After acotado; otros4xx dead-letter. Reenvio manual auditado conserva evento, valida alcance y no reabre terminales. Webhook entrante DevOps exige firma/autenticidad especifica proveedor, timestamp si soportado, dedup por proveedor/delivery_id y tamano<=1MiB antes de parseo; no exigir HMAC ficticio a protocolo que no lo provea, adaptador debe documentar equivalente seguro. Outbox con mutacion/auditoria en misma transaccion; red fuera de ella.

#### RN-12. Identidad federada

OIDC Authorization Code+PKCE/state/nonce, issuer/audience/JWKS verificados; SAML2 firma/assertion/audience/recipient/InResponseTo/expiry y replay-cache usando libreria mantenida, sin XML externo/XXE; LDAP solo LDAPS o STARTTLS verificado, filtros escapados, bind tecnico minimo cifrado, nunca password corporativa persistida. Asociacion por issuer+subject o identificador estable AD, no solo email. Correo verificado y vinculo a usuario existente requieren confirmacion segura, no auto-link por coincidencia. JIT desactivado hasta mapeo probado de departamento/rol; solo lider/colaborador iniciales y departamento obligatorio, nunca admin/gerente desde un claim arbitrario. Roles permitidos siguen exactamente los cuatro actuales. Desactivacion/cambio de alcance revoca sesiones; sincronizacion IdP debe tener ventana maxima de revocacion acordada y ensayada antes de activar. Login federado termina en misma sesion local/cookie/CSRF/memoria/Web Locks, no tokens IdP en storage. Mantener al menos un admin local de emergencia probado, MFA/reautenticacion para cambios sensibles en fase de endurecimiento; no apagar todos los caminos de recuperacion.

#### RN-13. Calendario sin reescritura

Dias laborales ISO1..7 y festivos con fecha civil, nombre y ambito org/departamento, unicidad por calendario/fecha; departamento hereda o reemplaza calendario de forma explicita/versionada. N dias de alerta en modo natural o habil y zona BD, sin modificar due_date/original_due_date/completed_at, RN-02/RN-06 ni reconstruir fotos. Cambiar festivo no reenvia notificaciones ya entregadas. Recurrencia usa calendario/revision capturados y preview, sin trasladar silenciosamente un compromiso.

Feeds iCal privados de solo lectura por usuario/scope, UID estable, DTSTART/DTEND de fecha con extremo final exclusivo segun iCalendar y etiquetas distintas para inicio/vigente/original; sin mover fechas por zona del navegador. URL-capacidad firmada revocable/expirable, no JWT access ni token en logs/Referer, no-store, sin busqueda publica ni terceros por defecto. Cada lectura revalida usuario/rol/alcance; C solo asignadas, nunca objetivos/metricas/evaluaciones. CalDAV/Graph/Google usan credenciales write-only y permisos minimos de lectura/publicacion unidireccional; edicion remota no cambia OCOTE. Bidireccionalidad requiere otro contrato/autorizacion.

#### RN-14. Dependencias e impedimentos

Arista explicita predecessor_task_id -> successor_task_id en mismo plan/departamento, sin self-loop, duplicado, tarea cerrada editable ni ciclo transitivo. Alta/baja logica y cierre verifican grafo bajo lock por plan antes de tareas UUID ordenadas; validar recursivamente tambien bajo concurrencia. C no enumera dependencias de tareas no asignadas. Predecesora incompleta bloquea cierre de sucesora, no cambia su etapa; no mueve fechas/avance. Alertar atraso solo sobre alcance autorizado. Impedimento registra tarea, reason, opened_at UTC, owner_user_id elegible, closed_at/resolution y version; multiples intervalos pueden coexistir. Tiempo acumulado es union de intervalos UTC, sin doble conteo ni uso como score. Abrir/cerrar impedimento no mueve workflow; etapa blocked sigue siendo otra decision autorizada. El cierre de tarea exige impedimentos resueltos, sin borrar historia.

#### RN-15. Plantillas y recurrencia

Solo plantillas creadas por la empresa, versionadas, sin catalogos o instancias precargados. Tipos plan/objetivo/tarea con subtareas/checklist y referencias a catalogos existentes; copiar crea IDs nuevos con template_version, sin copiar originales/cierres/actores/auditoria/evidencias. Usuario confirma responsables/rangos/horizontes/fechas y preview de contencion; ninguna plantilla completa opera como seed. Schedule desactivado al crear, regla estructurada diaria/semanal/mensual/anual, intervalo1..366, inicio/fin u occurrence_count1..1000, zona/calendario y politica explicitamente elegida para fin de mes/inhabil. No evaluaciones recurrentes ni periodos RN-06 automaticos. Cada ocurrencia usa UNIQUE(schedule_id,scheduled_for) e idempotency_key, actualiza historial/outbox atomicos y nunca duplica tras reinicio; skip/missed/catch-up limitados y auditados, maximo100 ocurrencias por ejecucion. Antes de generar revalidar permisos del propietario/plan activo; si fue revocado se pausa, no eleva privilegios.

#### RN-16. Campos y etiquetas

Definicion por entity_type=plan/objective/task, key estable1..64 con patron [a-z][a-z0-9_]*, label1..120, tipo text/number/date/boolean/select/multi_select/url, departamento opcional, etapas aplicables y version. Tipos no cambian tras primer valor; opciones tienen UUID/code estable, se desactivan sin borrar valores. Limites text<=2000, decimal precision18/scale4, URL https<=2048 sin fetch, multi_select<=50 opciones; maximo50 definiciones activas por tipo/ambito en primera entrega. Obligatorios al crear/entrar en etapa cuando aplique, no invalidan retrospectivamente tareas/fotos ni alteran RN-03; preflight muestra afectados antes de activar requisito. Sin filas/DDL por campo, consultas tipadas/indexadas con allowlist y alcance. Etiquetas con nombre1..60 normalizado/ambito/color de conjunto accesible; sin valores ejecutables, formulas o HTML. Metadata adicional no participa en score ni cambia snapshot RN-06 v1; incluirla en futuras fotos exigiria version de calculo/contrato nueva, conservando finales previas.

#### RN-17. Colaboracion contextual

Comentarios texto plano1..10000, referencias estructuradas a usuarios/evidencias/eventos visibles del mismo recurso. Hilos con parent_comment_id opcional del mismo recurso, padre inmutable y profundidad maxima5; sin ciclos ni traslado entre tareas/objetivos. A/L/C escriben en tareas autorizadas; G puede comentar como colaboracion, no adjuntar evidencia ni ejecutar workflow. Objetivos: A/G escriben, L lee/comenta propio; C sin hilos de objetivo. Menciones solo a usuarios activos que pueden leer ese recurso, revalidado al enviar; autocomplete no enumera otros departamentos para L/C. Edicion/anulacion por autor en recurso abierto o admin con motivo; revisiones append-only, anulacion es tombstone no DELETE y conserva respuestas. Cerrado: solo lectura; no editar texto historico o foto. Historial de revisiones conserva mismo alcance, nunca expone contenido a nuevos destinatarios por mencion.

#### RN-18. Notificaciones, busqueda y vistas

Reglas declarativas trigger/evento + condiciones allowlist + destinatarios/canales, sin scripts. Disparadores: asignacion/mencion, N dias antes de vencimiento, atraso, solicitud/decision de fecha, impedimento y evaluacion final; N entero0..365 y modo natural/habil. Outbox persiste hecho, worker dedup por evento/regla/version/destinatario/canal, revalida alcance antes de transportar y aplica cuotas/quiet hours con zona personal validada o zona org explicita. Horario silencioso aplaza, no borra, con vencimiento y resumen opt-in; contenido externo minimo/enlace autenticado, nunca adjuntos o nombres de tareas no autorizados. Canal departamental requiere audiencia autorizada verificada por admin; si no se garantiza, solo aviso generico sin titulo/persona/fechas ni enlace-capacidad. Entrega significa aceptacion proveedor, no lectura humana; in-app unread/read es estado personal versionado, sin marcar por GET.

Busqueda PostgreSQL full-text de planes/objetivos/tareas/comentarios permitidos, sin secretos, borradores gerenciales para L, evidencia binaria ni usuarios fuera de catalogo. Aplicar permisos antes de ranking/facetas/conteos/snippets; ranking de relevancia documental nunca de personas. Vista guardada almacena JSON de filtros permitidos/version de esquema, no SQL; personal del autor o departamental publicada por A/L, G puede publicar global para A/G sin ampliar alcance. Cada lectura reevalua permisos vigentes. Revocacion invalida caches/indices derivados; no copia datos sensibles en un favorito.

#### RN-19. Importacion y exportacion ampliadas

Solo A/G planes/objetivos y A/L tareas de alcance; C sin centro masivo. CSV UTF-8/XLSX sin macros/formulas/enlaces externos, antivirus y parser mantenido; maximo inicial1000 filas,100 columnas,10MiB comprimidos/64MiB expandidos/100000 celdas, ratio ZIP<=100, siempre ademas de limite BD menor o igual. Dry-run puede guardar job/staging cifrado/expirable y errores por fila/columna, nunca entidades de dominio; captura hash de archivo/mapeo/config/catalogos y permisos. Mapeo allowlist, no original_due_date/completed_at/historia/roles/estado final; alta fija original desde due_date, sin upsert destructivo. Vista previa no ejecuta formulas ni contenido activo.

Commit explicito con expected_version del job, idempotency_key y hash de preview; revalidar permisos/config/versiones/cupos bajo locks canonicos. Un error revierte lote completo (incluida auditoria/outbox); cambios concurrentes invalidan preview con409, no aplicar filas buenas en silencio. Jobs son trazabilidad, no justifican commits parciales de negocio. XLSX neutraliza formulas igual que CSV y escribe texto como texto; PDF sin recursos remotos/JS/HTML arbitrario. Export ejecutivo A/G/L segun F6, C403, export_max_rows+1/16MiB y auditoria fail-closed; evaluaciones solo finales desde foto original con calculation_version/zona/corte, sin recalcular ni sumar ranking. Un hash de reporte no es firma electronica/legal ni cambia la foto sellada.

#### RN-20. Operacion y conservacion

Consola solo admin reautenticado para backup/update; separa salud sanitizada de secretos/rutas. Backend runtime no ejecuta shell/pg_restore/Alembic ni adquiere credenciales migrador. Agente local de operaciones con protocolo autenticado, comandos/argumentos fijos y destinos aprobados ejecuta jobs con lock/maintenance y protocolo guia05 seccion7. En BD gestionada solo capacidades explicitamente homologadas; no afirmar que puede administrar host/PITR del proveedor. Restore siempre aislado, switchover otra aprobacion; UI no ofrece sobrescribir origen.

Retencion es politica versionada con categoria/dias/legal_hold/responsable/aprobacion; evidencia/task_history/audit_events/originales/finales/releases terminales no se borran por configurar dias ni por cambiar storage. Purga futura exige nueva especificacion legal/tecnica y autorizacion separada. Operaciones temporales de prueba y staging caducado no son evidencia publicada; su limpieza aislada se audita. Desactivar proveedor no elimina objetos ni rompe lecturas historicas: conservar referencia/version y acceso autorizado hasta migracion de objetos verificada. Sin custodia/suplente, D07 resuelto y ensayo de recuperacion con claves/archivos, no entrega productiva.

### Matriz empresarial por rol

#### Contrato F10 Autorizado (2026-11-26)

Alcance de esta entrega: cuatro flags instalados `notifications`, `email_notifications`, `corporate_messaging`, `calendar_feeds`, sin filas habilitadas automaticamente. Correo/mensajeria requieren ademas integrations y notifications; feeds requieren calendar/calendar_feeds. Ausencia/desactivacion falla cerrado sin alterar originales/RN-03/RN-06, ni borrar bandeja/historia. Solo admin reautenticado configura/prueba/activa conectores y reglas; cada usuario gestiona exclusivamente sus preferencias, bandeja y feeds con alcance vigente. No destinatarios/roles arbitrarios ni pruebas libres de usuarios no admin.

Propuesta0009: notification_connectors, notification_connector_checks, notification_rules, notification_preferences, notifications, notification_deliveries, notification_dispatches y calendar_feeds. Reutilizar encrypted_secrets/secret_key_versions/transactional_outbox; no adaptar migraciones aplicadas ni mezclar configuracion multicanal con el registro legacy singleton de almacenamiento. Reglas tipadas: asignacion/mencion, upcoming_due/overdue con N0..365 natural/business, solicitud/decision de fecha, impedimento y evaluacion final; destinatarios derivados y canales explicitamente aprobados, expiracion/reintentos/cuotas acotados. Quiet hours con zona IANA y DST, sin defaults personales/organizativos inventados. Preferencias ausentes/no opt-in no autorizan envio. Dedup incluye evento/regla/ID/version/destinatario/canal/conector; dispatch registra incluso cero destinatarios para no atascar el cursor. GET no marca leido; read exige version/motivo y solo cambia estado personal.

Conectores organization/department, revision/estado probado separados de activacion; secretos omitidos conservan, cadena vacia rechazada y ningun GET devuelve ciphertext/token/URL secreta. SMTP TLS/STARTTLS con CA/hostname y direcciones aprobadas fijadas por intento; Slack/Teams webhooks cifrados y Telegram bot token cifrado, endpoints permitidos sin proxy generico/redirects. Prueba viva explicita/rotulada sin negocio, version/rate-limit/auditoria y resultado sanitizado; activar exige misma revision probada en10min. Audiencia no homologada recibe exclusivamente aviso generico sin titulo/persona/fechas/enlace-capacidad. Entregas con lease/fencing, red fuera de transaccion de dominio, revalidacion antes de cada intento, backoff/quiet hours/expiracion y terminales inmutables; timeout es ambiguo, no exactly-once. Sin adjuntos ni transporte configurado automaticamente.

API base /api/v1: GET notifications y notification-preferences; PATCH notification-preferences; POST notifications/{id}/read; GET/POST notification-rules y PATCH notification-rules/{id}; GET/POST notification-connectors, PATCH notification-connectors/{id}, POST .../{id}/tests, /activate, /deactivate y GET .../{id}/health-checks; GET/POST integrations/calendar-feeds y POST .../{id}/revoke; GET calendar-feeds/{id}/content con capacidad firmada. Todos los listados paginados/alcance antes del limite, cambios con reason/expected_version y409 sin retry. Feed muestra token una vez, persiste hash/verificador y referencia de firma cifrada, expira/revoca/revalida rol/asignacion; no JWT, logs de URL ni Referer. iCal con UID estable por entidad/tipo, fechas civiles/DTEND exclusivo/escape y folding RFC5545, limite sin truncar y no-store/no-referrer; nunca escribe fechas OCOTE. UI standalone Material/tokens OCOTE/radios8px, controles etiquetados/teclado/contraste,409 conserva y bloquea hasta descarte.

Son permisos adicionales futuros, sujetos a modulo/alcance servidor; no conceden facultades nuevas al MVP actual. A=admin, G=gerente, L=lider, C=colaborador.

| Accion | A | G | L | C |
| --- | --- | --- | --- | --- |
| Configuracion/flags/seguridad/branding/boveda/conectores/SSO/API keys | Global, reautenticar sensible | No | No | No |
| Salud/backup/releases/retencion/actualizaciones | Global, capacidades acotadas | No | No | No |
| Calendarios/definiciones de campos/etiquetas/plantillas globales | Gestion global | Lectura aplicable | Lectura aplicable | Solo valores/contexto asignado |
| Plantillas departamentales y schedules | Global | Plan/objetivo global, no ejecutar tareas | Tareas propias del departamento | No |
| Dependencias/impedimentos/valores de campos en tarea | Gestion global | Lectura global, sin workflow | Gestion departamento | Lectura asignada; abrir/resolver impedimento propio autorizado |
| Campos en planes/objetivos | Gestion global | Gestion global | Lectura departamento | Contexto minimo, sin campos gerenciales |
| Comentarios/menciones | Recurso visible | Global visible, sin evidencia/workflow | Departamento | Tareas asignadas, no objetivos |
| Notificaciones/preferencias/vistas personales/feed privado | Propias | Propias con alcance global | Propias/departamento | Propias/asignadas |
| Reglas externas/canales/feeds habilitados por rol | Gestion global | No | No | No |
| Vistas compartidas | Global | Global para A/G | Departamento | No publica; personal |
| Busqueda | Global autorizada | Global autorizada | Departamento/finales | Solo asignadas/contexto minimo |
| Importar | Global segun tipo | Planes/objetivos | Tareas departamento | No |
| Export ejecutivo | Global | Global | Departamento/finales | No |

### Contrato comun de formularios y API futura

Angular standalone/reactivo/Material existente; rutas /administracion/configuracion, /administracion/integraciones, /administracion/operacion y /preferencias. Ninguna ruta existe por documentarla. Campos etiquetados con tipo indicado abajo, requeridos salvo condicion/opcional explicitos; selects solo enumeraciones/catologos autorizados, toggles para binarios, number con limites y sin coercion de strings, fechas civiles date y expiraciones datetime-local convertidas a UTC con zona visible. Campos secretos password write-only con autocomplete apropiado, nunca precargados ni lectura via icono; indicador fijo Secreto configurado/ultima rotacion y comandos Reemplazar/Probar. Credenciales/tokens/URLs con secreto siempre omitidos en respuestas, errores, telemetria y logs. Sin mascaras que envien asteriscos como password; IP/CIDR, hostname y URL muestran ejemplo de formato no valor operativo predeterminado.

Todo guardar/activar/desactivar/revocar/rotar incluye reason10..2000 y expected_version entero>=1, salvo alta (version1); las revocaciones rapidas usan motivo de comando explicito y confirmacion, no motivo historico precargado. GET metadatos/paginacion5/10/20/50, limite API<=100, cursor vinculado al filtro, sin conteos ajenos. Errores problem+json/request_id preservados:401 sesion;403 modulo/accion;404 fuera de alcance;409 VERSION_CONFLICT/CONFIG_DEPENDENCY/SETUP_ALREADY_COMPLETED;413 limites;422 campo/config invalido;429 cuotas;503 dependencia/clave/auditoria.409 conserva borrador, bloquea reenvio y exige descarte/recarga; nunca repetir comando automaticamente. Secretos permanecen solo en memoria del formulario mientras se resuelve conflicto, se vacian al cerrar/descartar/salir, sin storage ni historial del navegador.

Estados: loading, vacio/sin configurar, draft/inactive/active, probando, prueba sana/fallida/expirada, guardando, guardado,409 bloqueado y503 fail-closed. Boton de prueba requiere formulario valido, configuracion guardada y version vigente; doble clic single-flight, respuesta sanitizada con codigo/latencia/checked_at/config_version y nunca payload/credencial. Pruebas que envian correo/chat/ping o escriben objeto requieren confirmacion del destino. La salud tecnica no equivale a aceptacion de seguridad/negocio. Desactivar conserva referencias/historial.

El agregado /configuration no duplica datos: cuatro settings actuales conservan su tabla/clave y el formulario combina sus proyecciones con politicas/perfil/flags. Todos los caminos de escritura, incluidos endpoints administrativos existentes adaptados en la fase autorizada, incrementan la revision global y las versiones de filas afectadas bajo el mismo lock. Cambios del agregado envian expected_version global y versiones de sus miembros; ningun endpoint antiguo puede dejar caches o requisitos sin invalidar.

| API futura, base /api/v1 | Entrada/resultado y control |
| --- | --- |
| GET /setup/status; POST /setup/connection-tests, /setup/install, /setup/admin, /setup/complete | Solo capacidad temporal instalador ligada a equipo/sesion TLS/CSRF, nunca publico por no haber usuarios; pasos versionados, install202 job, cerrar definitivamente al completar |
| GET /configuration; PATCH /configuration; GET /configuration/revisions | Proyeccion admin, cambios tipados atomicos/expected_version/reason; secretos via comando separado |
| GET/POST /integrations; GET/PATCH /integrations/{id} | Tipo/proveedor/ambito/config no secreta permitida; version/estado y descriptores secret_configured |
| POST /integrations/{id}/secret-replacements, /tests, /activate, /deactivate | Secreto o tipo de prueba permitido + expected_version/reason; pruebas202 check_id, comandos200, nunca GET secreto |
| GET /integrations/{id}/health-checks; GET /integrations/health-checks/{check_id} | Admin, paginado/resultado sanitizado y revision probada |
| GET/POST /integrations/api-keys; POST /integrations/api-keys/{id}/rotate, /revoke | Scopes/alcance/expiracion/CIDR, one-time token solo201/rotacion, resto metadata |
| GET/POST /integrations/webhook-subscriptions; PATCH /integrations/webhook-subscriptions/{id}; POST .../{id}/ping, .../{id}/replay | Admin; replay requiere delivery_id terminal elegible/version y no modifica dominio |
| GET /integrations/webhook-deliveries | Admin, filtros suscripcion/estado/fecha, respuesta sin secreto/cuerpo sensible |
| POST /integrations/devops/{provider}/{id}/events | Excepcion de sesion humana: verificacion proveedor/firma/limites/dedup antes de procesar; ID no autentica |
| GET/POST /integrations/calendar-feeds; POST .../{id}/revoke | Preferencia/feed propio si habilitado, token una vez; lectura /calendar-feeds/{id}/content con capacidad firmada y alcance vigente |
| GET/POST /calendars, /templates, /custom-fields, /tags, /notification-rules, /saved-views | CRUD logico tipado, alcance de matriz; PATCH versionado/comandos de desactivacion, sin DELETE historico |
| POST /tasks/{id}/dependencies, /tasks/{id}/impediments; POST /impediments/{id}/resolve | Version tarea/recurso/grafo bajo locks; no PATCH etapa/avance implicito |
| GET/POST /tasks/{id}/comments, /objectives/{id}/comments; POST /comments/{id}/revise, /annul | Texto/referencias/menciones/version; revisiones anexadas sin UPDATE de contenido historico |
| GET /notifications, /search; POST /notifications/{id}/read; PATCH /notification-preferences | Propio/alcance antes de conteos/consulta; GET no muta |
| POST /templates/{id}/preview, /generate; GET/POST /recurrence-schedules | Generacion con preview_hash/expected_version/idempotency_key y responsables/periodos explicitos |
| POST /imports, /imports/{id}/dry-run, /imports/{id}/commit; GET /imports/{id}/errors | Upload controlado, mapeo/preview_hash/version/idempotencia;202 job, commit todo-o-nada |
| POST /executive-exports; GET /executive-exports/{id} | Tipo task/final_evaluation, filtros/ID/format CSV-XLSX-PDF,202 si job, descarga autenticada acotada |
| GET /operations/health, /operations/jobs; POST /operations/backups, /operations/updates, /operations/restore-verifications | Admin reautenticado; capacidad agente/manifest/destino aislado/version,202 job; sin comandos/rutas libres |

Las rutas de detalle/revocacion con puntos suspensivos en la tabla son abreviaturas del prefijo de esa fila, no URLs literales. Nuevos DTO/codigos/OpenAPI se aprobaran con pruebas de contrato por fase, sin cambiar retroactivamente endpoints F6. Toda coleccion distingue acciones de lectura del comando versionado de mutacion.

### Formularios de instalacion y configuracion

| Formulario | Campos y validacion exacta de primera entrega | Comandos/permisos |
| --- | --- | --- |
| Conexion inicial | mode select local_portable/external; host text DNS/IP sin esquema; port number1..65535; database text identificador PG<=63 bytes, contrato exacto ocoteAppDatabase mientras D06 no cambie; runtime_user y migrator_user text distintos, passwords password write-only; sslmode select require/verify-ca/verify-full; CA file PEM publico<=1MiB sin clave privada, huella mostrada; hostname de certificado y timeouts1..30s; modo local muestra destino vacio/servicio y confirmacion, no ruta data libre | Probar conexion y permisos por ambos roles, luego Instalar; solo capacidad instalador. verify-full obligatorio externo/gestionado; require/verify-ca disponibles para diagnostico aislado, no habilitan instalacion remota ni downgrade. Local portable loopback sin TLS solo excepcion D06 explicitamente aprobada, no modo SSL permisivo implicito |
| Primer admin y cierre setup | email email normalizado<=254; display_name text1..120; password/confirmation password12..128 exactas; nombre organizacion text1..120, timezone select IANA con propuesta America/Mexico_City confirmada; origen HTTPS validado por supervisor, no cabecera fabricada | Crear primer admin con lock/usuarios=0, cerrar setup y revocar capacidad; completar catalogos/limites/grafo desde UI sin seeds; no reabrir por quedar cero filas accidentalmente |
| Configuracion/modulos/limites | enabled_modules checkbox por codigo subtasks/due_date_requests/comments/dependencies/tags/custom_fields/integrations; page_sizes multi-checkbox5/10/20/50 conserva5, initial_page_size fijo5; evidence_max_bytes number1..10485760/export_max_rows1..10000 usan claves existentes; import_max_rows1..1000/import_max_bytes1..10485760/export_max_bytes1..16777216, todos enteros; reason textarea y versiones | Solo admin; Validar impacto, Guardar/Activar; limites subordinados a techos de release, inicial incompleto no se rellena con defaults |
| Seguridad | password_min_length number12..64, password_max_length fijo128; require_upper/lower/digit/symbol toggles opcionales, comprobacion comprometidas fija habilitada; access_ttl_seconds60..600, refresh_absolute_seconds3600..604800, failed_attempt_threshold3..10, failed_window_seconds60..900, lockout_seconds60..3600; todos number enteros; reason/version | Solo admin reautenticado; Validar impacto/Guardar. No campos para apagar CSRF/Secure/HttpOnly/Web Locks/auditoria/fail-closed ni editar algoritmo JWT/roles/formulas |
| Branding | organization_name text1..120 respeta clave actual (sin truncar nombres previos1..160); logo file PNG/JPEG<=1MiB; welcome_text/footer_text textarea<=500 cada uno sin HTML; token_overrides editor de pares token permitido + color input hex sRGB6 digitos, parejas de contraste y previsualizacion | Solo admin; Subir/validar logo privado, Vista previa1280/360/zoom, Guardar/Activar si contraste/foco validos. Nombres existentes121..160 se conservan; reducir limite de alta no habilita truncar datos |
| Boveda/rotacion | Proposito permitido select, secreto password; en edicion solo configurado/rotated_at/version; raiz SO no editable ni visible en Angular | Reemplazar/Probar; rotacion maestra por asistente de custodia supervisado, no campo libre de MASTER_ENCRYPTION_KEY en UI de negocio |

### Formularios del centro de integraciones

Campos comunes: name text1..120, scope select organization/department, department_id obligatorio solo departamental, is_active toggle mediante comando separado, reason y version; connect_timeout_seconds number1..10 y read_timeout_seconds1..30, salvo streaming antivirus con limite especifico. Admin exclusivamente; G/L/C ni menu ni GET metadata. Numeros son enteros salvo indicacion; ocultar campos de otro proveedor y rechazarlos en API, no conservar secretos ocultos al cambiar tipo.

| Conector | Campos dinamicos y validaciones | Prueba/activacion |
| --- | --- | --- |
| Evidencia local | provider=private_local; private_root text absoluta bajo volumen privado aprobado por instalador, fuera checkout/releases/public y sin symlink/junction de escape; evidence_max_bytes number1..10485760; allowed_mime multi-select PDF/PNG/JPEG no vacio; retention_days number>=politica minima aprobada o null conservacion indefinida, nunca purga | Probar lectura/escritura/borrado aislado, ACL/espacio/hash; ruta del SO no sale en GET de usuario operativo |
| Evidencia S3 | provider=s3; endpoint URL HTTPS<=2048 sin credenciales/query; bucket text3..63 segun proveedor; region text1..64 cuando proveedor la exige; access_key password write-only y secret_key password write-only; isolation_prefix text1..200 sin .. ni separadores de escape; address_style select virtual_hosted/path conforme proveedor; TLS obligatorio; limites/MIME/retencion iguales | AWS S3/MinIO/R2 son objetivos de adaptador, no compatibilidad certificada. Rechazar bucket publico y permisos generales; prueba UUID de prefijo aislado y atestacion politica privada |
| Evidencia Azure | provider=azure_blob; endpoint URL HTTPS; container text3..63 conforme Azure; auth select managed_identity/shared_key; account_name text3..24; account_key password solo shared_key; managed_identity_id opcional segun host homologado; prefix/limites/MIME/retencion iguales | Prueba aislada con identidad minima/contendor privado, no enlace publico ni cambio de backend de objetos historicos |
| Antivirus | mode select clamd_tcp/local_socket/local_container; host text y port number1..65535 en TCP/contenedor; socket_path text absoluta aprobada solo socket; connect_timeout number1..10s, read_timeout1..120s; max_stream_bytes1..10485760 y >=evidence_max_bytes; signatures_max_age_hours1..24; fail_closed indicador fijo no editable | Verificar firmas y ejecutar prueba de escaneo sintetico; TCP solo loopback/red privada autenticada con tunel TLS homologado si cruza host, clamd no se presume TLS nativo; contenedor no concede acceso Docker/shell desde API |
| Correo | transport select smtp/http; SMTP host/port1..65535, security select TLS/STARTTLS sin plaintext, verify_peer fijo; auth username text y password write-only o identidad aprobada; HTTP provider select adaptador permitido, base_url HTTPS/token write-only; sender_email email, sender_name text1..120; rate_per_minute1..1000 dentro cuota homologada; test_recipient email explicitamente confirmado | Enviar correo de prueba rotulado, destino y resultado auditados sin cuerpo/token; no open relay ni destinatario libre por usuario no admin |
| Mensajeria | platform select teams/slack/telegram/discord/google_chat; auth select webhook/bot solo combinaciones soportadas por adaptador; webhook_url password write-only (puede contener token) o bot_token password; destination text1..200/canal verificado por adaptador; casillas upcoming_due/overdue/due_date_request/blocked/evaluation_finalized, adicionales asignacion/mencion cuando RF-32 disponible; herencia global/departamental RN-10 | Enviar mensaje de prueba; aprobar audiencia/alcance antes de datos, no asumir que conocer URL garantiza confidencialidad |
| Repositorios/DevOps | provider select github/gitlab/bitbucket; instance_url URL HTTPS SaaS o self-hosted permitido; auth select app/token segun proveedor; app_id/client_id text y private_key/token write-only; incoming_webhook_secret password; repository_allowlist multi-select IDs previamente verificados; task_code_pattern text declarativo prefijo OCOTE- y digitos positivos, sin regex ejecutable/retroceso ilimitado | Probar acceso lectura/repositorio y ping firmado. Codigo de tarea es alias unico proyectado, no reemplaza UUID; asociacion revisable y visible segun tarea. Sin automatizar RN-03, fechas ni cierre |
| Identidad OIDC | enabled toggle; issuer_url HTTPS exacta; client_id text1..200/client_secret password (cliente confidencial); redirect_uri solo lectura generada del origen sellado; scopes permitidos openid/profile/email; mapping email/name/department/initial_role con paths allowlist, default_role select lider/colaborador explicitamente elegido; jit toggle; emergency_local_admin toggle protegido | Probar descubrimiento/issuer/JWKS/flujo con identidad de prueba autorizada y atributos redactados. No activar sin mapeo, emergencia y revocacion probados |
| Identidad SAML2 | entity_id/IdP SSO URL HTTPS; metadata upload XML<=1MiB sin DTD/XXE o URL permitida; certificados de firma publicos vigentes, signing_key privada write-only si aplica; SP entity/ACS solo lectura; NameID estable y mapping/JIT/emergencia iguales | Probar metadata y asercion firmada/replay con libreria homologada; no pedir Client Secret OIDC a SAML |
| Identidad LDAP/AD | server hostname, port1..65535, security LDAPS/STARTTLS; CA publica; base_dn text<=1024, bind_dn text/bind_password write-only; user_filter plantilla de atributos permitidos con parametros escapados, no LDAP arbitrario; stable_id_attribute allowlist; mappings/JIT/emergencia RN-12 | Probar bind/busqueda acotada con cuenta tecnica minima; prohibir LDAP simple sin TLS y no almacenar password del usuario |
| API key | name text1..120; scopes multi-checkbox allowlist lectura/escritura RN-11; departments multi-select permitidos; allowed_cidrs lista validada IPv4/IPv6 opcional; expires_at futuro<=90dias UTC; sin rol admin seleccionable | Crear muestra token una sola vez en dialogo sin storage; Rotar y Revocar con confirmacion/version. GET solo prefijo/fecha/scopes/estado |
| Webhook saliente | url URL HTTPS<=2048 sin credenciales; signing_secret password write-only generado por servidor si operador confirma generar; events multi-checkbox allowlist no vacio; backoff_base_seconds/max_delay_seconds/max_attempts/timeout_seconds segun RN-11; scope/department y enabled | Disparar evento ping sintetico; visor5/10/20/50 con status/fecha/latencia/codigo/attempt, sin cuerpo ni URL secreta; replay controlado |
| Calendarios | connector select ical_feed/caldav/outlook/google; enabled_roles multi-checkbox admin/gerente/lider/colaborador global por admin; feed personal scope derivado servidor, expiry date<=90dias y token firmado generado; CalDAV collection_url HTTPS/username/password write-only o OAuth aprobado; Outlook/Google tenant/issuer/client_id, client_secret o refresh credential write-only, calendar_id text; sync_direction fijo ocote_to_calendar | Probar descubrimiento/permisos con calendario aislado, Generar/Revocar feed propio; admin no recibe token privado de otro usuario. Consentimiento scopes minimos, sin sincronizacion bidireccional |

### Formularios operativos empresariales

| Vista/formulario | Contrato de campos y acciones | Permiso / trazabilidad |
| --- | --- | --- |
| Calendario laboral | name1..120, scope/department, weekday checkboxes ISO1..7 al menos uno, holidays editor date/name1..120, year filtro no generador de feriados; inheritance select inherit/replace; preview de N dias natural/habil | A configura, demas lectura aplicable; version/reason, revision no cambia RN-02 |
| Dependencia/impedimento | selector tarea predecesora del mismo plan/depto, tipo fijo finish-to-finish para cierre; impedimento reason10..2000, owner_user_id elegible, resolution10..2000 al resolver; abierto/cerrado solo servidor | Matriz; versiones de tareas/grafo/impedimento, audit y task_history; duracion solo lectura |
| Plantilla/recurrencia | tipo/ambito/titulo, campos/subtareas/checklist estructurados, responsables y fechas relativos a ancla explicitamente elegida; preview completo; schedule frecuencia/intervalo/inicio/fin o cantidad/zona/calendario/fin-mes/inhabil/missed_policy skip o catch_up_bounded | A global, G plan/objetivo, L tareas depto; Confirmar generacion, Pausar; version/idempotencia sin defaults de responsables |
| Campo/etiqueta | entidad/key/label/tipo/ambito, limites RN-16, opciones code/label ordenadas y activas, required toggle y stage_ids/department; tag nombre/ambito/color accesible | Solo A define, valores por matriz; preview afectados/Guardar/desactivar, no renombrar key/tipo en uso |
| Comentarios | textarea texto plano, parent_comment_id opcional elegido con Responder, selector menciones y referencias evidence_id/history_id verificados, revision_reason para editar/anular; historial/hilo paginados | Matriz, autor/version y expected_task_version en tarea/revision de objetivo en objetivo; revisiones append-only, en cerrado solo leer |
| Regla/notificaciones | name, trigger select, N number0..365 y day_basis natural/business para vencimientos; condiciones allowlist, destinatarios elegibles, canales habilitados, enabled; preferencias por usuario canales opt-in, quiet_start/end time y timezone select IANA | A reglas, cada usuario preferencias; bandeja unread/read paginada, simulacion sin envio y prueba explicita |
| Busqueda/vistas | query text1..200, entity filters permitidos, chips/facetas de alcance; nombre1..120, visibility personal/department/global segun matriz, filtros serializados no SQL | Cada usuario su busqueda; compartir no comparte permisos; version en vista |
| Importacion | file CSV/XLSX RN-19, entity_type select permitido, mapping origen->campo allowlist, preview errores row/column/code, preview_hash/version | A/G/L segun entidad; Analizar, Simular, Confirmar lote; sin descarga de entrada con formulas sin neutralizar |
| Export ejecutivo | entity select tasks/final_evaluation, filtros o final_id, format CSV/XLSX/PDF, metadata corte/zona/formula y rows esperadas autorizadas | A/G/L; Preparar/Descargar acotados, no totales/fotos para C |
| Consola | pestañas salud/respaldos/releases/retencion/actualizaciones; metadatos PG/storage/scan/conectores/ultimo backup, manifest firmado select desde catalogo aprobado, destino backup perfil aprobado, retention categoria/dias/legal_hold/responsable | Solo A; Probar salud, Solicitar backup, Verificar restore aislado, Aplicar actualizacion con doble confirmacion; no SQL/shell/ruta de restore libre, no purga |

### Aceptacion transversal empresarial

Cada RF exige prueba positiva/negativa por los cuatro roles y acceso URL/API directo; filtros y trabajos asincronos revalidan alcance. Formularios a1280px CSS usan dos columnas cuando quepan y una a360px, labels/errores en flujo, textos largos parten, botones no salen de viewport, objetivos tactiles/foco/lector/zoom200% y tokens OCOTE. Tablas solo scroll interno y pager5/10/20/50; modales con altura/scroll interior y acciones accesibles. Se verifican vacio/sin configurar, prueba fallida/expirada,409 conservado,503, secreto nunca legible y desactivacion con dependencias. Integraciones usan sandbox autorizado, nunca el origen F6 ni mensajes reales para aparentar prueba. Seguridad requiere ensayos SSRF/rebinding/replay/firmas/tag AEAD/rotacion/restore y carreras de DAG/import/jobs, con evidencia nueva por fase. Estos son criterios futuros, no validaciones ejecutadas por esta tarea documental.

### Aclaracion D06 y autorizacion F7 (2026-11-25)

F7 esta expresamente autorizada; F8..F12 no. LUIS ANGEL VALLEJO - DESARROLLADOR es autor unico del producto y del entorno local de ingenieria, no operador/suplente ficticio de cada organizacion cliente. La ausencia de segundo operador interno no bloquea el desarrollo local autorizado. La custodia de una instancia cliente es independiente: configuracion administrativa versionada/auditada en BD con nombre y contacto de titular y suplente, ambos distintos tras normalizar espacios/case; campos vacios o repetidos mantienen custody_complete=false. No seeds, identidades inventadas ni aprobacion automatica. Salud/checklist muestran por separado autor unico, custodia cliente completa/incompleta y verificaciones tecnicas; completar contactos no certifica restore, antivirus, capacitacion ni entrega productiva. Conserva permisos admin, reason, expected_version/409 y auditoria sanitizada; los contactos no se exponen a otros roles.
