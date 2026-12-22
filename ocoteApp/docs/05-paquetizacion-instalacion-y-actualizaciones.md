# OCOTE: paquetizacion, instalacion y actualizaciones

## 27. Ensayo De Subtareas0017 (2026-12-21)

El paquete requiere 17 revisiones y el runtime espera `20261221_0017`. No arrancarlo
sobre0016. No se aplica0017 ni se recompila el instalador en este incremento.
La puerta previa a empaquetar sigue siendo PG1 real sobre PostgreSQL18.4. Desde la
raiz del checkout, en Git Bash con el cluster local autorizado activo y roles separados:

```bash
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=1 PYTHONPATH=backend \
  PYTHONUTF8=1 PYTHONIOENCODING=utf-8 \
  backend/.venv/Scripts/python.exe -B -m tools.delivery_recovery pg1 \
  --schema-step 0016-0017 --pg-bin database/postgres/bin --port 5432
```

El selector captura las credenciales sin eco. Solo usa bases UUID aisladas: crea tarea,
subtarea e historial sinteticos en0016, restaura el dump cifrado y migra ambos destinos.
Comprueba detalle vacio, versiones/filas anteriores, no-op y catalogos/ACL/seguridad;
restaura tambien el dump final0017 en una tercera UUID para `compare_release_snapshot`.
El engine temporal conserva `NullPool`/dispose en finally. Se cierran las conexiones
directas antes de migrar o volcar, sin aumentar limites del rol. PG0 no certifica el
restore real; no reutilizar los artefactos rc32 como si contuvieran0017.

## 26. Evidencia Por Tarea Y Ensayo0016 (2026-12-21)

[Acta58](03-estado-actual-y-roadmap.md#58-evidencia-obligatoria-por-tarea0016-2026-12-21)
registra head20261221_0016/16 revisiones.0015 y anteriores inmutables. Nueva columna
tasks.requires_evidence BOOLEAN NOT NULL DEFAULT false; datos/historia/versiones
anteriores conservados, sin privilegios SQL nuevos ni cambio de politica de archivos.
El runtime0016 requiere esquema0016: no desplegarlo directamente contra0015.

El Administrador puede quitar evidencia obligatoria global de Completado en Etapas
con el comando administrativo versionado existente. No se hace automaticamente:
active "Requiere evidencia para completar" solo en las tareas formales que correspondan.
Admin/lider en su departamento pueden editar tareas abiertas; la regla OR de etapa/
cierre de tarea y la seleccion verificada siguen siendo servidor, no solo checkbox.

Desde raiz Git Bash con PostgreSQL18.4 de desarrollo ya activo y roles existentes:

```bash
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=1 PYTHONPATH=backend PYTHONUTF8=1 PYTHONIOENCODING=utf-8 backend/.venv/Scripts/python.exe -B -m tools.delivery_recovery pg1 --schema-step 0015-0016 --pg-bin database/postgres/bin --port 5432
```

El programa captura postgres/migrador sin eco; no passwords/DSN por argumentos o chat.
Default pg1 ahora0015-0016; pasos historicos disponibles con selector explicito.
Ensayo en tres UUID propias: fuente0015 con tarea/historia sinteticas y zona UTC,
dump cifrado/descifrado autenticado/restore UUID, upgrade0016/no-op en fuente y destino,
requires_evidence=false/version1/historial preservado; segundo dump cifrado0016 y
restore en tercera UUID, compare_release_snapshot de catalogos reales/ACL/seguridad/
datos y no-op. Temporales/UUID se limpian en finally, nunca el origen del operador.

delivery_support solo permite la columna nueva boolean/NO/default false y valores
false para tareas anteriores. No normaliza true/null/string ni cambios historicos;
un origen0016 conserva sus flags en no-op. El comparador estricto de pg_restore18.4
y cercos/firma/backup/reapertura no se relajan para aprobar. Este ensayo no se ejecuto
en la implementacion actual; gates PG0/Angular no lo sustituyen.

No cambiar rc31, instalacion/LOCALAPPDATA, claves, servicios o historiales para simular
actualizacion. Solo tras PG1 aprobada procede un nuevo artefacto firmado coherente
con0016 y actualizacion autorizada usando el protocolo vigente; no reusar recover
rc28 como actualizador generico ni modificar evidencias firmadas anteriores.

## 25. Catalogo21 Y Puerta De Entrega0015 (2026-12-21)

[Acta57](03-estado-actual-y-roadmap.md#57-catalogo-ampliado-de-evidencias0015-2026-12-21)
registra decision21/0015, conservando0014 ya versionada de174a2. No alterar payload
rc30, evidencia firmada ni migraciones0001-0014. Nuevo paquete requiere15 revisiones
y ensayo PG1 real0014->0015, no basta PG0 ni compilacion Angular.

La politica vigente contiene21 tipos curados y categorias; tipos base pdf/png/jpeg
y limites globales/proveedor no se regeneran. Nuevos formatos solo se habilitan por
Administrador con reautenticacion/motivo/versiones/auditoria. Defender/ClamAV o modo
StructuralOnly auditado siguen obligatorios, sin fallback ante error. Archivos
documentales siempre se descargan como attachment/nosniff, nunca HTML en OCOTE.

Validacion: firmas/Pillow acotadas para WebP/GIF/TIFF; ZIP seguro+mimetype/body/
manifiesto para ODF sin Basic/Scripts/referencias activas; UTF-8 sin NUL para texto,
JSON sintactico, XML sin DTD/XXE, RTF basico sin objetos. YAML no se interpreta ni
adquiere permisos de ejecutar etiquetas. No nuevo pin, libreria ni privilegio SQL.

Desde raiz Git Bash con PostgreSQL18.4 de desarrollo ya activo y roles existentes:

```bash
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=1 PYTHONPATH=backend backend/.venv/Scripts/python.exe -B -m tools.delivery_recovery pg1 --schema-step 0014-0015 --pg-bin database/postgres/bin --port 5432
```

Captura postgres/migrador sin eco; prepara dos UUID, fuente0014/datos validos, dump
cifrado/descifrado autenticado/restore/migracion0015/no-op en ambos destinos, catalogos
vivos/ACL/seguridad y preservacion. Limpia UUID propias en finally, nunca ocoteAppDatabase.
No se ejecuta este ensayo en la implementacion actual. El default del comando pg1
ahora selecciona0014-0015; los ensayos historicos requieren --schema-step explicito.
Solo tras aprobarlo procede nuevo build firmado y actualizacion con protocolo vigente;
no reusar el recuperador historico rc28 como actualizador generico ni reescribir0014.

## 24. Politica De Evidencias0014 Y Puerta PG1 (2026-12-21)

[Acta56](03-estado-actual-y-roadmap.md#56-politica-curada-de-evidencias0014-2026-12-21)
registra implementacion y gates offline, no aplicacion ni promocion.0014 posterior
a0013 agrega politica global curada y amplia CHECK de MIME, conservando techo10 MiB,
datos/evidencia/historia/configuracion y privilegios. Paquete nuevo exige14 revisiones.

Antes de empaquetar el salto0014 debe aprobar el ensayo real PG18.4 en dos UUID aisladas:
fuente0013/datos validos/tamano4096, pg_dump cifrado, descifrado autenticado, pg_restore
administrador solo en UUID, migracion0014/no-op, catalogos vivos/ACL/seguridad y datos
originales preservados. Nueva fila base solo pdf/png/jpeg; snapshot de cada segunda
corrida identico. finally limpia UUID propias con identidad/owner/sesiones, sin FORCE.

Desde raiz en Git Bash, PostgreSQL18.4 de desarrollo ya activo, roles existentes:

```bash
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=1 PYTHONPATH=backend backend/.venv/Scripts/python.exe -B -m tools.delivery_recovery pg1 --schema-step 0013-0014 --pg-bin database/postgres/bin --port 5432
```

Captura postgres/migrador con getpass sin eco, secretos solo memoria y entorno privado
acotado de pg_dump/restore. No migra ocoteAppDatabase ni inicia cluster de desarrollo.
PG0 omite el ensayo; un test omitido no aprueba la puerta. Para reproducir el salto
historico0012->0013 usar `--schema-step 0012-0013`.
El recuperador rc28 no constituye una autorizacion ni un actualizador de0014.

Tras futura entrega firmada y upgrade autorizado, Administracion -> Configuracion ->
Politica de evidencias controla tipos/tamano con reautenticacion/motivo/versiones.
Parametros conserva evidence_max_bytes; destinos externos solo restringen sus propios
tipos/limites. Probar/activar almacenamiento y proveedor sigue separado, fail-closed.
Metadata de tareas muestra interseccion y minimo efectivos, no promete antivirus cuando
el modo auditado es StructuralOnly. Cambiar tipos no reescribe ni retira archivos previos.
No SQL/PG1/instalacion/LOCALAPPDATA/commit ni cambios de protegidos en esta pasada.

## 23. Comparador0013 Y Recuperacion Verificada (2026-12-21)

[Acta54](03-estado-actual-y-roadmap.md#54-comparador0013-y-recuperacion-verificada-rc28-2026-12-21)
registra defecto/regresiones y limites. Normalizacion estricta de los dos indices0012
aplica a descendientes por ascendencia Alembic; forma/catalogo/tabla de verdad y resto
del snapshot siguen estrictos. Diagnostico DELIVERY_* conserva subetapa/secciones/
indices/hashes, nunca SQL, datos o secretos. No cambiar revisiones ya aplicadas.

Antes de empaquetar cualquier nuevo salto de esquema, PG1 real de extremo a extremo
debe aprobar contra PostgreSQL18.4 y UUID aisladas. PG0/mocks/no-op simulado no lo
sustituyen. Desde raiz en Git Bash, con el PostgreSQL de desarrollo ya iniciado y
roles existentes (el comando no inicia el cluster ni cambia privilegios):

```bash
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=1 PYTHONPATH=backend backend/.venv/Scripts/python.exe -B -m tools.delivery_recovery pg1 --pg-bin database/postgres/bin --port 5432
```

Captura postgres y ocote_migrador sin eco; GetPassWarning bloquea si no hay captura
segura. Crea dos UUID propias, prepara0012/datos sinteticos, dump AES-GCM, descifrado
autenticado, pg_restore administrador solo en UUID, migracion0013/no-op y comparador
real de ambos catalogos/seguridad. finally intenta limpiar todas las UUID propias
con OID/owner/sesiones verificados, sin FORCE. Nunca migra ocoteAppDatabase.

Recuperacion especifica de rc28, solo tras PG1 aprobada y decision del operador:

Cerrar OCOTE Desktop y detener por cuenta del operador el PostgreSQL de desarrollo
antes de recuperar: ambos perfiles usan5432. El recuperador exige el puerto libre,
no detiene procesos preexistentes ni confunde el cluster de desarrollo con el propio.

```bash
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=0 PYTHONPATH=backend backend/.venv/Scripts/python.exe -B -m tools.delivery_recovery recover --base "$LOCALAPPDATA/OCOTE"
```

1. Verifica pendiente rc28/intento exacto, firma/ancla/manifiesto/root y backup original;
  respalda archivos y hashes bajo desktop-installation/recovery-UUID antes de iniciar PG.
2. Captura postgres/migrador con getpass, runtime desde DPAPI o getpass. Solo admite
  PG propio inicialmente detenido, nunca PID ajeno/borrado de PID. Confirma directorio
  real/instancia/head0013/request/version/estado en REPEATABLE READ READ ONLY.
3. Restaura before.dump.enc autenticado en una UUID nueva, verifica fuente0012,
  preservacion, migra0013 y exige no-op. Nunca restaura sobre el origen.
4. Compara datos originales/catalogo/triggers/ACL/politicas/boveda/raiz con origen;
  solo descuenta la release d963a21d-2bce-4d1a-9b29-37c6008d7590 del ledger esperado.
5. Locks/sin escritores/revalidacion/no-op preceden CAS version1/validation/running
  del mismo intento. No INSERT ni nueva release; fallo no retira mantenimiento.
6. Genera complete.json HMAC ligado al ZIP rc28 original, backup, instancia/release/
  request y mantenimiento. Nunca sobrescribe un complete diferente ni el failure original.
7. Usa resume_reopening/reopen TLS estricto y cierre cooperativo; detiene PG propio
  antes de cerrar el pendiente y confirmar commit_transition/binding rc28. Limpia UUID
  y garantiza intento de stop en finally. Fallo conserva/reconstituye cercado y evidencia.

No reemplazar archivos instalados por el checkout, instalar otra version, borrar marcas,
repetir upgrade() ni conceder privilegios. Herramienta externa no altera ZIP/proof/firma.
La evidencia nueva registra fallos sin sobrescribir la carpeta upgrade original. Si
existen recibos parciales de reapertura incompatibles o no puede acreditarse cierre,
bloquea para diagnostico; no promete reintento automatico ni rollback de datos.
Esta pasada solo implementa/valida offline: PG1 y recuperacion quedan para el operador.

## 22. Oleadas De Endurecimiento rc27 (2026-12-07)

[Acta50](03-estado-actual-y-roadmap.md#50-oleadas-p0-p1-p2-para-rc27-2026-12-07)
registra fuentes/gates P0->P1->P2 y limites. No nuevo EXE ni permiso de instalar sobre
operador; perfil y database/data intactos. Protegidos/locks no cambian.

Desktop detecta pending antes de reemplazar payload y ofrece reanudar con operador,
config original, firma Ed25519, HMAC, instancia, TLS y artefacto exactos. Validacion
previa no inicia PG; luego runtime temporal, reopen y STOP limpio antes de confirmar
binding. Sin complete autentico solo diagnostico; no reset de maintenance/pending.
Fallo temprano verificado sin mutacion conserva reintento existente. Web reabrir usa
target pendiente validado sin cambiar state/TLS/origen, no supervisor Desktop.

Instalador espera IPC; Python vivo bloquea copia y PG solo fast/wait, sin immediate.
Presupuesto de disco incluye payload/version/cluster/backups. Solo retira obsoletos
del inventario anterior verificado y hash igual, nunca desconocidos/datos. Reemplazo
Inno sigue sin ser transaccion atomica NTFS; corte requiere reparacion validada, no
rollback de datos silencioso. Promocion de build reintenta5 bloqueos5/32, sin overwrite.

Job KILL_ON_JOB_CLOSE restringido al navegador del perfil UUID: PG/pg_ctl/host/SQL
quedan fuera. Arranque parcial de PG registra propiedad bajo lock antes de salir por
error. Perfil Desktop32MB shared_buffers/20 conexiones/2MB work_mem/autovacuum y
durabilidad on; Web conserva perfil previo. PoolDesktop2/Web3,overflow0,recycle1800s;
concurrenciaHTTP8/64. Limites SQL existentes intactos. No objetivo RAM acreditado.

Bytecode backend derivado CHECKED_HASH dentro del payload/inventario Desktop, ligado
a fuente del ZIP firmado; loader mantiene **file**, verifica fuente/cache y no altera
ZIP Web. Recepcion metadata reutiliza snapshot del mismo proceso sin omitir firma ni
deep-on-change. Logs tecnicos2MiB/14dias/3 rotaciones; limpieza solo perfiles UUID con
cierre verificado/recibo, nunca activos o perfil personal. No purga auditoria/evidencia.

Upgrade Desktop tiene presupuesto1800s cooperativo por checkpoints seguros;120s para
reapertura. No se mata SQL al expirar el global; operacion en curso debe finalizar
seguramente. Imports/reportes mantienen limites; spool/transporte privado no elimina
los buffers finales AEAD ni autoriza archivos sin scanner o configuracion explicita.
ParalelismoPG/imports se difiere por frontera de bootstrap/propiedad, no se debilita.

Gates647 aprobadas/47 omitidas,Angular286/286,production453.40kB/59archivos,Ruff/pip
aprobados. PG/instalacion/reinicio reales pendientes; pruebas sinteticas no homologan
cliente ni convierten rc26 en rc27. Comandos de revision/commit/build futuro en acta50.

## 21. Reapertura Temporal Y Recuperacion rc25 (2026-12-06)

[Acta49](03-estado-actual-y-roadmap.md#49-reopen-rc25-y-recuperacion-pendiente-2026-12-06)
registra inspeccion estrictamente de solo lectura, causa, inventario y plan. El host
temporal liga cache a config.parent/desktop/verification, nunca al directorio del log.
Config de upgrade bajo desktop-installation usa desktop-installation/desktop/verification;
el config normal bajo OCOTE sigue usando OCOTE/desktop/verification. La misma regla
se valida en el CLI antes de run/STOP; --reopen con JSON/EOF tiene su rama separada.

Fallo de cierre no sustituye la causa primaria: failure.json conserva code/phase y
cleanup_code seguro; launcher.log recibe DESKTOP_REOPEN:causa. Rechazos de ruta,
manifiesto/estado/recibo/HMAC/TLS/salud y timeout/salida/cierre tienen codigos propios,
sin secretos. Mantenimiento/pending no se retiran por corregir solo el codigo.

Instancia observada: complete rc25 verificado-pendiente segun recibo, sealed0012,
mantenimiento activo, pending rc25 y binding rc23. Reabrir exige el mismo ZIP/manifiesto
rc25 y recibo autenticado; rc26 no puede satisfacer sus hashes. No instalar otro payload
primero, repetir upgrade ni borrar marcas. El helper corregido se usa externamente
en una recuperacion autorizada separada, primero runtime en mantenimiento/pipe abierto,
despues reopen con solo operador, STOP/cierre verificado y confirmacion del mismo intento.
Solo tras eso procede la actualizacion normal a rc26 con nueva evidencia y backups.

La orquestacion de reanudacion debe validar pendientes/recibos y usar las primitivas
existentes de reapertura/commit; no es un bypass ni un comando automatico incorporado
al instalador por esta correccion. No se autoriza operacion del perfil por este documento.
Gates250/2 omitidas, Ruff aprobados; proceso/DPAPI/TLS/HMAC nativos con SQL sintetico,
sin nuevo EXE/SQL real/keygen/commit. Firma y mecanismos Web/tools.delivery intactos.

## 20. Apertura Desktop Y Recepcion Local (2026-12-06)

[Acta48](03-estado-actual-y-roadmap.md#48-arranque-desktop-cancelable-y-recepcion-rapida-2026-12-06)
registra diagnostico previo, mediciones y gates. Es cambio de fuentes sin nuevo EXE:
rc23/firma/proof no se alteran y no incluyen esta correccion. No autoriza instalacion,
SQL, keygen, publicacion o commit; Web/tools.delivery conserva su contrato independiente.

Una apertura estable puede reutilizar recepcion de verificacion profunda protegida por
DPAPI CurrentUser/DACL privada en desktop/verification. Vincula ruta/inventario/metadata
de todas las entradas del runtime. Falta/corrupcion/cambio exige verificacion profunda
cancelable antes de crear otra recepcion; no acepta un hash externo como autoridad.
Cada apertura verifica Ed25519 del manifiesto del ZIP con la publica autorizada y el
hash del artefacto procedente del inventario previamente verificado. El host verifica
independientemente el bundle y release antes de cargar backend. Setup/upgrade y los
verificadores sin recepcion conservan hashing profundo. No descarga ni residente AV.

Esta politica no acredita hashing actual de cada byte: detecta cambios ordinarios de
size/mtime_ns/ctime_ns/identidad/tipo/atributos, no un ataque del mismo usuario capaz de
restaurar metadata o controlar DPAPI/Python/ancla. CPython/bootstrap siguen formando
parte de la raiz confiable del EXE; el ancla offline no se presenta como firma nueva.
Primera apertura o cambio no tiene la latencia de una recepcion ya establecida. El
payload describe la politica dentro del manifiesto/ancla; no puede llevar una recepcion
DPAPI portable creada en el equipo del desarrollador para otro usuario/host.

X durante STARTING cancela el preflight y solicita STOP al host propio, sin destruir
antes el splash. Antes de entrar a runtime-build no existe PG iniciado por ese host y
puede salir codigo0 inmediatamente. Despues siempre HTTP -> pool -> PG propio/fast;
un timeout conserva cierre pendiente visible, no fuerza PG para cumplir <2s. El mutex
vivo no se borra por un IPC roto: se ofrece STOP autenticado/espera o soporte. Solo
reserva Win32 adquirida permite sustituir un registro huerfano. PROBE necesita respuesta
del hilo UI y ventana visible; RUNNING sano enfoca/reutiliza y CLOSING espera sin duplicar.

launcher.log registra LAUNCHER_BOOT desde la primera instruccion del pyw, ENTRY_VERIFIED,
TK_READY/PRIVATE_ACL/IPC_ACQUIRED/BUNDLE_VERIFY/SIGNATURE_VERIFIED/BOOTSTRAP_END/HOST_SPAWN,
con timestamp UTC, PID y launcher_elapsed_ms; etapas del host conservan elapsed_ms
relativo al host. No registra secretos. Un proceso nuevo no equivale a disco frio;
piloto tras reinicio, foco Chromium y latencia con PG real requieren nueva validacion.

## 19. Ciclo Desktop Y Reemplazo Gestionado (2026-12-04)

Gate local final aprobado en [acta47](03-estado-actual-y-roadmap.md#47-ciclo-desktop-y-actualizaciones-sucesivas-2026-12-04):
Inno/SQL aislados, dos upgrades sucesivos, reparacion/desinstalacion/reinstalacion con
preservacion y cero fallas. La reserva Inno usa propiedad del mutex/abandono, no existencia.
PGDATA canonico y upgrades SQL activos se protegen antes de terminar procesos; no matar
un administrador en mitad de backup/migracion para liberar binarios. Ensayo no es
homologacion de host cliente/Authenticode/GUI/custodia. Candidato nuevo separado de
versiones fallidas; nunca desactivar huella estable ni modificar evidencia firmada.

[Acta47](03-estado-actual-y-roadmap.md#47-ciclo-desktop-y-actualizaciones-sucesivas-2026-12-04)
gobierna este incremento. Cerrar no requiere igualar ZIP nuevo con release viejo. Solo
se detienen procesos propios verificados por ejecutable/comando/handle y PGDATA. IPC
ausente no autoriza matar por nombre. PG usa pg_ctl fast y, como ultimo recurso,
immediate con recuperacion WAL; no borrar PID ni afirmar cierre limpio de ese ultimo modo.

Copiar binarios no actualiza SQL. Primera apertura exige firma/ancla/version, preflight
de roles/instancia, respaldo cifrado autenticado/restaurado antes del origen y despues
no-op/migracion/preservacion/reapertura TLS. Solo entonces revincula config/binding.
Mismo artefacto permite reparar; downgrade/otra clave/misma version con otro hash bloquean.
Desinstalar conserva datos/llaves. Reintento solo por fallo temprano demostrado y sin
mantenimiento/recibo terminal; pendiente historico desconocido requiere revision, no
borrar marcas ni mover desktop-config.json. OWNER RIGHTS requiere propietario actual;
Everyone/enlaces siguen rechazados y migrador no adquiere privilegios permanentes.

Build autorizado sin commit: bash packaging/build-desktop.sh VERSION_RC
--working-tree-pilot. Exige huella estable por etapa/proof firmado/salida nueva; modo
normal exige Git limpio. LifecycleRoot/LifecycleId son solo para ensayo con raiz/AppId
separados, sin accesos/GUI. No distribuir esa variante al operador. La tarea
OCOTE Desktop: ciclo Inno aislado usa solo datos sinteticos. [Guia desktop](../desktop/README.md).

## 18. Fuente Versionada De Empaquetado (2026-12-02)

[Acta35](03-estado-actual-y-roadmap.md#35-herramientas-de-empaquetado-versionadas-2026-12-02) y [packaging/README](../packaging/README.md) sustituyen los scripts externos de la seccion17 como fuente operativa. OCOTE-Releases solo contiene insumos, trabajo de construccion y entregas. Los scripts se recuperan del clon, no de esa carpeta eliminable; ninguna llave, wheel o binario se versiona en packaging/.

Desde ocoteApp/Git Bash: bash packaging/prepare-offline-inputs.sh regenera offline-inputs/python31312, con Python3.13.12 x64/Tcl-Tk8.6.15/60 wheels por hashes/licencias/inventarios/piloto. Si existe exige --force o --inputs con ruta nueva; --force conserva respaldo y valida antes de promover, no borra carpetas ajenas. Sin Git limpio requerido para preparar; sin claves ni PostgreSQL ejecutados. No redistribucion homologada por copiar Python corporativo.

bash packaging/build-web.sh VERSION y bash packaging/build-desktop.sh VERSION requieren Git limpio en ocoteApp, signing-private.pem/signing-public.pem existentes en OCOTE_SIGNING_DIR o LOCALAPPDATA/OCOTE/release-signing y version nueva. Nunca keygen/commit/tag/push; no --tag ni --postgres-dir externos. Web entrega seis archivos: ZIP/SIG/publica/CMD principal/wrapper de compatibilidad/SHA256SUMS. Desktop requiere insumos aprobados y piloto -rc\*/Inno7/Spanish, usa ZIP firmado del mismo commit/ancla y las definiciones DesktopVersion/OfflinePayload, genera EXE/huella fuera del repo sin instalarlo.

render-web --output de packaging/ocote_release_tools.py usa solo la publica vigente, incrusta bootstrap y fingerprint; no reutiliza un CMD maestro de una carpeta externa ni crea claves. Se mantienen firma/target antes de extraer, identidad/estado/HTTPS, upgrade cifrado con restore aislado y reopen de seccion7. Los comandos construir/instalar necesitan sus permisos; solo la preparacion de insumos se ejecuto en esta pasada. Las secciones anteriores conservan contratos y antecedentes; requisitos de fuente/rutas/cantidad de archivos actuales en esta seccion.

## 17. Entrega Vigente Con Python3.13.12 (2026-12-01)

Esta seccion alinea las instrucciones operativas con [acta33](03-estado-actual-y-roadmap.md#33-migracion-controlada-a-python31312-2026-12-01) y [la guia desktop](../desktop/README.md). Sustituye referencias anteriores a Python312, cuatro archivos Web y wrappers antiguos; conserva las actas y resultados de sus fechas. La [seccion7](#7-actualizacion-controlada) sigue siendo la fuente unica del protocolo de actualizacion. Actualizar estos documentos no autoriza construir, firmar, instalar, publicar, conectar PostgreSQL ni reutilizar capturas administrativas.

### Requisitos Y Estado Actual

- Windows de64 bits, Python3.13.12 exacto para las herramientas y el runtime incluido. pyproject permite >=3.13,<3.14 y Ruff usa py313; el builder y los scripts externos comprueban el parche3.13.12. Otro SO o parche requiere validacion propia.
- Las60 versiones de bibliotecas se conservaron. El lock se regenero con hashes de wheels Windows313 y se instala con --require-hashes/--only-binary, sin compilar fuentes ni actualizar versiones. No acredita compatibilidad Linux/nube.
- Python3.13.12/Tcl-Tk8.6.15,60 wheels, licencias e inventarios ya estan preparados para pruebas en OCOTE-Releases/offline-inputs/python31312. No se mezclan con312. Procedencia/redistribucion, piloto y operacion cliente siguen pendientes; pilot_only=true y production_approved=false no se cambian para saltar esa aprobacion.
- El codigo incluye doce revisiones y head20261130_0012. Ultimo origen documentado0011/72 tablas/12 releases terminales; no se consulto para esta alineacion. Upgrade0011->0012 o no-op0012 requiere el protocolo y una autorizacion nueva, no otro Setup sobre origen.
- Puntos1/2/3/4 y orientacion de formularios estan implementados. Los nombres espanoles no reemplazan UUID/codigos en comandos ni amplian permisos. Pruebas locales mas recientes: PG0863 aprobadas/109 omitidas/13 advertencias,82 desktop incluidas, Ruff backend/pip aprobados; no se repiten por editar documentos.
- pip-tools7.5.2 no funciona con la API interna de pip26.3. El lock se compilo en un entorno aislado3.13.12/pip25.3, conservando el pin pip26.3 del proyecto; regeneraciones autorizadas deben reproducir ese compilador y las restricciones de los pins originales, no parchear dependencias.

### Construir Una Entrega

Comandos para una operacion futura autorizada, desde ocoteApp en Git Bash, con Git limpio, claves aprobadas y una version nueva. v1.2.0-rc3 es solo ejemplo; comprobar que no exista antes de usarla:

```bash
bash ~/OCOTE-Releases/build-web.sh v1.2.0-rc3
```

Salida: OCOTE-Releases/v1.2.0-rc3/web/, con **cinco archivos**: ocote-v1.2.0-rc3.zip, su .zip.sig, ocote-release-public.pem, ocote-web-instalar.cmd y SHA256SUMS.txt. Los primeros cuatro permiten instalar; el quinto registra huellas. Publica/fingerprint y huellas se confirman por un canal independiente. release.sh delega a build-web.sh; ambos aceptan version y --tag, **no --postgres-dir**. Cuando crean un ZIP nuevo incluyen database/postgres mediante tools.delivery package. Solo ese CLI directo permite elegir u omitir --postgres-dir. No copiar data/logs/secretos.

```bash
bash ~/OCOTE-Releases/build-desktop.sh v1.2.0-rc3
```

Salida: OCOTE-Releases/v1.2.0-rc3/desktop/, con OCOTE-Setup.exe y su huella. El generador comprueba ZIP/insumos y compila Inno; no instala ni ejecuta el EXE. Los insumos piloto solo permiten versiones de prueba con sufijo. Web y desktop pueden compartir el ZIP de una version compatible, pero cada salida debe ser nueva. La suite Angular completa sigue siendo un gate previo aparte; reutilizar un ZIP exige firma/target/capacidad verificados, no reemplaza esas revisiones. --tag requiere permiso propio y solo envia una etiqueta Git: no fusiona ramas ni publica assets automaticamente.

Builder desktop exige inventario ocote-python313-tk-v1/python_version=3.13.12, python313.dll, arbol exacto/licencias, wheels completas y ZIP firmado que declare python=3.13.12. Sonda Python exacto/x64/Tcl/imports/pip check antes de emitir payload final. Inno exige DLL313; archivo faltante, building.json o failed.json bloquean. Originales312 y rc1/rc2 anteriores se conservan; no renombrar ni reetiquetar como313. Las instrucciones manuales vigentes estan en [desktop/README](../desktop/README.md#preparar-y-compilar-ocote-setupexe).

### Instalar Web Y Mantener Las Rutas

TI prepara una cuenta Windows persistente, Python3.13.12 x64 y cryptography confiable **antes** de verificar la entrega, ademas de HTTPS, PostgreSQL y permisos. El bootstrap no instala su verificador desde un ZIP sin autenticar. En cmd, dentro de la carpeta recibida con un solo ZIP:

```bat
ocote-web-instalar.cmd instalar
```

Comprueba ancla/firma/integridad/target antes de extraer a una carpeta por version y preparar sus bibliotecas. ocote-cliente.cmd maestro solo delega al nuevo comando y lo necesita junto a el; las copias antiguas de entregas312 siguen siendo historicas. Estado nuevo inexistente antes de Setup, administrador/contrasenas/emparejamiento humanos, sin seeds. No borrar estado parcial para repetir la instalacion.

| Ubicacion Web por defecto                       | Funcion                                                                                             |
| ----------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| C:/OCOTE/versions/<hash-manifest>/release       | Aplicacion verificada; su Python esta en backend/.venv/Scripts/python.exe. No una carpeta fija app. |
| C:/OCOTE/web-profile.json                       | Rutas e identidad de la instalacion; no inventarlas ni editar estado a mano.                        |
| C:/OCOTE/delivery/<hash-manifest>               | Copia persistente del ZIP/firma/publica.                                                            |
| C:/OCOTE/state y tls                            | Estado privado separado de versiones y certificados; no crear state antes de Setup.                 |
| C:/OCOTE/logs                                   | Logs tecnicos privados, sin credenciales.                                                           |
| C:/OCOTE/evidencia-upgrade/<UUID>/complete.json | Recibo de un intento nuevo, nunca carpeta fija reutilizada.                                         |
| C:/OCOTE/pending-update.json                    | Actualizacion pendiente hasta reapertura verificada; no borrarlo para reintentar.                   |
| C:/OCOTE/plantillas/<UUID>/operations           | Plantillas nuevas para revision de TI; generarlas no instala tareas.                                |

OCOTE*WEB_HOME elige carpeta privada antes de instalar (default C:/OCOTE); ORIGIN/PORT/BEHIND_PROXY, con prefijo OCOTE_WEB*, definen juntos origen HTTPS y puerto interno del proxy aprobado. OCOTE_WEB_WHEELHOUSE permite --no-index/--find-links con todas las wheels aprobadas; sin ella se descargan bibliotecas de PyPI, nunca automaticamente al abrir el icono desktop. OCOTE_WEB_PG_BIN selecciona binarios aprobados para actualizar si no vienen en el paquete. Para localhost el bootstrap usa CA distinta del servidor y no instala confianza Web automaticamente; dominio empresarial/TLS/red/supervisor los prepara TI. Ver [entorno vigente](04-entorno-y-portabilidad.md#entorno-operativo-vigente-python31312-2026-12-01).

### Actualizar Sin Perder Datos

El proceso nuevo prepara la aplicacion313 en otra carpeta de version, conserva la anterior y aplica la seccion7: aprobar ventana/responsable, detener API y procesos que escriben, autenticar respaldo cifrado y comprobar restore aislado, actualizar destino autorizado, verificar preservacion y guardar recibo. El comando no detiene procesos por fuerza ni inicia automaticamente la API nueva.

```bat
ocote-web-instalar.cmd plantillas
ocote-web-instalar.cmd actualizar
ocote-web-instalar.cmd reabrir
```

Estas tres ordenes son referencias para momentos distintos, **no un bloque para ejecutar consecutivamente**. plantillas solo genera archivos; actualizar exige estado sellado/escritores detenidos/version nueva y genera UUID/recibo propios; antes de reabrir TI inicia la API de la nueva carpeta en mantenimiento, usando rutas del perfil/salida. reabrir valida recibo autenticado, instancia, artefacto y salud HTTPS antes de retirar mantenimiento. Fallo conserva estado/evidencia. Paso de una instalacion312 existente a313 necesita plan compatible y pruebas propias del verificador/interprete; no se acredita por la migracion local ni se cambian a mano perfiles/claves.

### Pendientes Para El Cliente

Aprobar redistribucion y riesgos; construir un ZIP firmado313 nuevo y EXE; autorizar pruebas reales0012/actualizacion/no-op/preservacion y piloto en PC limpia sin Python/Internet; homologar Web, antivirus/proveedores contratados, supervisor, custodia independiente, copia fuera del equipo y recuperacion. Firma Ed25519 no firma el EXE Windows: Authenticode y huella final corresponden al proceso del proveedor. No nuevos gates/SQL/servicios por esta pasada documental, ni renovacion de excepciones2026-12-24.

## 16. Instalador Desktop Autosuficiente Y Offline (2026-12-01)

[Acta31](03-estado-actual-y-roadmap.md#31-bootstrap-e-instalador-desktop-offline-2026-12-01)/[procedimiento de build](../desktop/README.md#preparar-y-compilar-ocote-setupexe). Autorizacion del Punto3 tras cierre de Puntos1/2, sin iniciar Punto4 ni PG1/origen. Sustituye para el instalador nuevo los requisitos historicos de Python del sistema/estado sellado previo de contrato14, sin alterar tools.delivery, su CLI web/servidor o el protocolo de actualizacion. No se copia ni invoca ocote-cliente.cmd desde escritorio.

El EXE incluye bootstrap confiable, CPython3.12 x64 completo con Tcl/Tk, dependencias preinstaladas offline por hashes del requirements.lock intacto y ZIP/SIG/publica aprobados. Inno usa Spanish.isl, privilegios del usuario, accesos al pythonw incluido con -I -S -B; no descargas ni deteccion de Python por registro. prepare_payload requiere runtime limpio/no venv, inventario exacto ocote-python312-tk-v1 con python_version/files/components/version/license_files y SHA256 aprobado independiente, mas wheelhouse completo compatible sin sdists. Comprueba copia, instala solo wheels --no-index/--require-hashes, compara pins/metadatos/licencias, ejecuta sonda de parche Python/x64/Tcl/imports y pip check antes del inventario final. SBOM CycloneDX1.6 contiene licencias completas codificadas, componentes y hashes de cada archivo del runtime; el SBOM del ZIP web sigue independiente dentro de ese ZIP. Un faltante bloquea build, conserva intento fallido y exige otra salida nueva.

La raiz de confianza es la procedencia/firma aprobada del EXE/CPython/bootstrap, no el hash adyacente a archivos arbitrarios. Antes de habilitar site, la entrada comprueba el arbol del bundle contra manifest/ancla distribuidos en el EXE y Ed25519/ZIP con cryptography del bootstrap aprobado. Solo despues puede importar aplicacion o extraer a una version nueva privada. Python y el verificador son parte de la raiz confiable necesaria para verificar, no codigo descargado del ZIP. La huella incluida detecta corrupcion, no se presenta como firma del instalador ni defensa contra sustitucion maliciosa por el mismo usuario. Rechazo de firma alterada, enlaces, rutas relativas/traversal, nombres Windows peligrosos, duplicados/colisiones y limites de archivo/expansion. Reuso de version solo con recibo y arbol exactos; sin extraccion/instalacion de dependencias en cliente.

Bootstrap prepara TLS fuera del release con DACL Win32 protegida exclusiva al crear y valida carpetas existentes sin reparar ACL ajenas. CA separada del servidor, SANlocalhost y loopback, vigencia/cadena/llave correspondientes; la llave CA solo existe en memoria y la del servidor permanece privada. TLS parcial/expirado/incongruente bloquea, nunca se regenera silenciosamente. Confianza opcional: dialogo explicito antes de instalar ca.crt en ROOT/CurrentUser mediante crypt32, sin LocalMachine ni ignore-certificate-errors. Rechazo del usuario no instala nada ni omite validacion TLS; el navegador puede bloquear hasta confianza aprobada. Configuracion de nueve rutas generada atomicamente bajo perfil privado; existentes y edicion avanzada se conservan. Pendiente de bootstrap o estado parcial/mantenimiento bloquea antes de crear mas carpetas/secretos.

Icono OCOTE: estado inexistente abre el mismo Wizard firmado en /instalacion dentro de Edge/Chrome App; crea Setup y prepara el arbol de evidencias del UUID real mediante Punto1. Emparejamiento de15min/una vez/capacidad de sesion solo memoria, codigo inicial solo pipe privado/dialogo, sin secretos en URL/logs. Primer admin, passwords, zona y aprobacion siguen humanos, sin seeds. El RuntimeDispatch existente activa API normal al sellar y Angular redirige /login en la misma ventana. Estado sellado verifica DPAPI/identidad y abre runtime; una caida nunca se interpreta como instalacion nueva. Sin reaplicar/migrar automaticamente instalaciones existentes. Cierre e IPC/propiedad de PG de Punto2 conservados.

Gates focales208 PG0/9 omitidas/5 advertencias,74 desktop incluidas; Angular20/20/Ruff/pip aprobados,25 focales tras sonda exacta. Native TLS/ACL solo temporales y runtime/wheels/PG/procesos simulados, sin CA real instalada ni GUI/SQL/origen/PG1. Inno7/Spanish disponibles; faltan runtime redistribuible limpio/inventario/licencias/huella, wheelhouse del lock y ZIP nuevo firmado con Puntos1/2. No nuevo EXE, piloto cliente ni homologacion por estos checks. Actualizaciones siguen seccion7 y preservan configuracion/estado/raiz/historia; Punto4 y remediacion de dependencias permanecen fuera del incremento.

## 15. Evidencias Privadas Y Cierre Visible (2026-12-01)

[Acta30](03-estado-actual-y-roadmap.md#30-evidencias-privadas-y-cierre-visible-2026-12-01)/[operacion desktop](../desktop/README.md). Incremento autorizado puntos1 y2, sin modificar instalador ni wrappers. Amplia el contrato14 unicamente para evidencias privadas y coordinacion visible; no cambia firma, trust anchor, TLS, permisos, revisiones ni gates de entrega.

La instalacion nueva prepara antes del sellado el arbol del usuario Windows del backend: LOCALAPPDATA/OCOTE/instances/identidad-UUID/evidence/{quarantine,objects}. La ruta se obtiene de Known Folder del SO, no del navegador. La metadata solo administrativa default_local_storage_root propone esa ruta sin crearla; configuracion existente prevalece. Guardar local_storage acepta la misma root explicita y prepara de forma idempotente antes de persistir, sin probar/activar. Cambio de raiz con evidencias mantiene EVIDENCE_STORAGE_MIGRATION_REQUIRED antes de preparar el destino. No hay migracion automatica, proveedor preconfigurado ni activacion implicita.

Cada directorio nuevo se crea mediante CreateDirectoryW con DACL protegida exclusiva del usuario en SECURITY_ATTRIBUTES y se valida con private_root. Nunca mkdir amplio seguido de reparacion de ACL. Carpetas existentes se validan y conservan con sus objetos; una ACL insegura bloquea, no se modifica. Enlaces/junctions, checkout/arbol Git y rutas relativas se rechazan. Fallo de configuracion no autoriza borrar carpetas/evidencias ni relajar permisos. Guardar->Probar->Activar conserva revision, motivo y prueba vigente.

El lanzador mantiene STARTING/RUNNING/CLOSING/STOPPED/STOP_PENDING y redisplay del splash durante cierre con progreso indeterminado. IPC privado autenticado devuelve solo estado, con lectura limitada en tiempo/tamano. Reapertura espera visualmente12s nominales, mas el intercambio acotado en curso, antes de avisar; nunca inicia otro runtime mientras conserva la reserva anterior. Una respuesta vacia no acredita RUNNING. Cancelacion termina el hilo de adquisicion antes de liberar el mutex. Cierre pendiente conserva coordinacion y requiere reintento explicito; no se fuerza ningun proceso. STOPPED exige salida confirmada de navegador/runtime propios. Runtime reutilizado o Remote no se detienen.

La observacion PG del host incluye ensure_started y PortablePostgres.prepare, tambien al fallar tras iniciar un cluster nuevo. Solo se conserva propiedad del proceso iniciado por ese host; PID, instante de inicio, directorio, puerto e imagen se revalidan antes de pg_ctl fast/wait. Cambio de identidad bloquea stop, sin borrar PID ni matar procesos ajenos. El lanzador sigue exigiendo instalacion sellada y no abre Setup automaticamente.

Gates focales:113 PG0 aprobadas/9 omitidas/4 advertencias,43 desktop incluidas; Angular11/11, Ruff backend/desktop y pip check aprobados. Win32 filesystem real solo en temporales; resto con dobles, sin PG1/SQL/origen/GUI real. Punto3 sigue sin implementar: futura entrega100% offline con Python3.12/Tk/dependencias aprobadas por hash/licencias/SBOM/Spanish.isl, pendiente de nueva autorizacion. Punto4 sin limpieza general de textos/UUID. No se declara nuevo EXE, paquete publicado ni homologacion por este incremento.

## 14. Canal De Escritorio Windows (2026-11-30)

[Guia de implementacion y compilacion](../desktop/README.md)/[acta29](03-estado-actual-y-roadmap.md#29-escritorio-windows-aditivo-2026-11-30). Capa aditiva desktop/ sin modificar tools.delivery, su CLI, backend/app, src ni revisiones0001-0012. Mismo ZIP web firmado/manifest/SBOM, no fork de aplicacion. La plantilla Inno consume ese ZIP y su payload extraido **despues** de verify-signature, agrega shell/icono/accesos a pythonw y conserva ZIP/SIG/publica/CMD. Shell/instalador necesitan procedencia y firma aprobadas aparte de la firma del ZIP. No se genera automaticamente OCOTE-Setup.exe con package ni se agrega al contrato publico de cuatro archivos sin una entrega propia aprobada.

Local requiere instalacion ya sellada y configuracion privada existente, origen exacto/TLS/CA, Python de runtime con dependencias verificadas; no convierte un doble clic en setup ni hace initdb/migraciones. Host verifica firma/arbol antes de importar el paquete, confirma instancia/manifest por salud HTTPS, reutiliza servicio existente sin poseerlo o inicia su propio runtime oculto. Cierre por canal privado a Uvicorn should_exit, PG solo si lo inicio el host y mantiene identidad; pg_ctl fast/wait, sin force-kill/borrar PID. Remote abre HTTPS sin procesos locales. Configuracion por usuario y perfil aislado, instancia unica con foco; sin bypass de TLS ni sesiones alternativas.

Las actualizaciones futuras comparten cambios de backend/src al construir/desplegar el mismo artefacto en web y desktop. No se actualiza desde Git ni se omite mantenimiento/backup/restore/reopen. Mantener el estado fuera del release y la identidad DPAPI; si cambia release_directory, actualizar rutas de desktop-config bajo procedimiento del operador. No usar desinstalacion o copia de EXE para restaurar/migrar datos. PWA omitida para no alterar la web; Inno/Python/Edge/Chrome y certificado se homologan en host limpio aparte. Gate actual PG0 791/109 omitidas/25 desktop/Angular239/Architect434.15kB/Ruff/pip, todo desktop simulado; ISCC ausente/EXE no compilado. No nueva autorizacion de operacion por estas instrucciones.

## 13. Validacion De Archivos Y Revision0012 (2026-11-30)

Incremento implementado y validado offline, no migrado. Nueva revision20261130_0012 posterior a20261126_0011 amplifica solo las restricciones necesarias para proveedores windows_defender/clamav/structural_only y marcas de escaneo veraces. Revisiones0001-0011 inmutables, sin seeds o cambios a datos previos. Un unico validador activo; Guardar->Probar->Activar, sin fallback silencioso. Defender solo ejecutable del sistema desde ubicaciones fijas verificadas, argumentos cerrados y timeout; ClamAV mantiene protocolo/antiguedad/resultado limpio exacto. StructuralOnly no es antivirus: validacion estructural del formato de cada modulo y activacion por admin con reconfirmacion de password, motivo y aceptacion de riesgo registrados en auditoria inmutable. API/UI/metadata distinguen Verificada con antivirus (proveedor) de Validada solo en formato (sin antivirus).

Compatibilidad del nuevo artefacto0011->0012 y0012->0012 implementada y comprobada con dobles: matriz explicita/doce revisiones/preservacion/grants/boveda/backup cifrado/restore aislado/segundo upgrade no-op antes de reapertura. El backup declara revision fuente real; el recibo vincula el target aislado verificado, no renombra un dump0011 como0012. Downgrade no automatico; fix-forward o recuperacion autorizada. En esta tarea no PG1/SQL/ocoteAppDatabase/database/data/capturas/PowerShell; pruebas offline no acreditan constraints reales, restore o motores reales. No instalar servicios ni actualizar wrappers externos automaticamente.

### Operacion De Proveedores Y Entrega v1.2.0

Solo Administrador usa PUT /api/v1/admin/integrations/{kind}, POST /test y POST /activation. kind es local_storage/clamav/windows_defender/structural_only para esta pantalla; ningun campo de ejecutable libre. Defender acepta solo timeout1..120 segundos, estructural objeto vacio, ClamAV mantiene port1..65535/timeout1..8. Guardar inactiva/invalida prueba; Probar no activa. Activar exige version probada y prueba de<=10min; cambiar validador desactiva y audita el anterior bajo serializacion e indice unico. Activar structural_only agrega current_password/risk_accepted=true/reason10..1000; la password no se devuelve/persiste y un faltante/error rechaza. Solo ese acto crea la aceptacion inmutable que el selector runtime vuelve a exigir.

Evidencia conserva extension/tamano BD/MIME/firma basica; imagenes de logos se verifican/recodifican con Pillow y CSV/XLSX conservan parser/limites propios. Metadatos de archivos incluyen validation_mode, antimalware_verified y validation_label; scan_version inicia ClamAV, WindowsDefender o StructuralOnly y evidencia scan_engine coincide. Salud avisa escaneo antimalware desactivado; errores de validacion se registran sin contenido/rutas/password. Fallo/amenaza/error/timeout del motor elegido nunca habilita formato automatico. La prueba Defender actual ejecuta una sonda limpia para verificar disponibilidad; no acredita deteccion real por una prueba simulada ni instala/actualiza el motor del SO.

Los argumentos del CLI tools.delivery se conservan; la entrega vigente de seccion17 contiene cinco archivos Web. build-web.sh/release.sh aceptan version nueva y --tag autorizado, no --postgres-dir: esa opcion pertenece al CLI package, que incluye0012 y su matriz firmada. ocote-web-instalar.cmd conserva confianza/quietud/backup/UUID/recibo/CA/identidad y paso separado de reabrir; ocote-cliente.cmd maestro solo delega. --pg-bin tiene default unicamente desde el arbol firmado coincidente. La inspeccion original de acta28 no modifico ni ejecuto wrappers; su reemplazo posterior se registro en acta33. No requisito nuevo de ClamAV, rutas libres de MpCmdRun ni StructuralOnly automatico. Otras copias antiguas requieren plan/adaptacion/pruebas antes de entregar; no se sobreescriben v1.1.0/manifests/evidencias anteriores.

Gates locales: PG0 766/109 omitidas/13 advertencias, Angular239/239/Architect434.15kB/Ruff/pip; [acta28](03-estado-actual-y-roadmap.md#28-validacion-de-archivos-y-revision0012-2026-11-30). Nueva instalacion/migracion0012 en host limpio requiere otra autorizacion de operacion y gates reales; no promocion automatica por estos resultados.

## 12. PostgreSQL Portable Integrado (2026-11-27)

Incremento de instalacion autorizado, no fase funcional ni nueva revision. package --postgres-dir incorpora explicitamente solo bin/lib/share y licencias del runtime en postgres/; sin bandera conserva paquete sin binarios. Rechaza enlaces/directorios ajenos, PG_VERSION/postmaster.pid/postgresql.conf/postmaster.opts/dumps/logs o carpetas de datos/backups/exports/locks. Minimos initdb/pg_ctl/postgres/psql/pg_dump/pg_restore .exe, inventario completo SHA256/firma Ed25519; database/postgres sigue ignorado, nunca binarios/data en Git. El runtime portable y su procedencia/licencias deben aprobarse antes de entrega real.

Wizard Local integrado solicita puerto libre loopback (5432 propuesto), ruta de datos nueva bajo estado privado y tres passwords independientes/fuertes postgres/migrador/runtime, solo memoria/write-only. ocoteAppDatabase se muestra readonly y backend Literal impide cambiarla. No solicita host/IP/CA al usuario Local; Externo/Nube conserva campos/roles/verify-full/CA y aprovisionamiento por DBA. Accion local unificada en instalacion: probar/preparar cluster nuevo/initdb UTF8 SCRAM por pwfile privado temporal, arrancar pg_ctl con logs privados, roles/base exacta/btree_gist por conexion superusuario solo local/temporal; despues ejecutar flujo0011/no-op/admin/DPAPI/RSA3072/sellado existente. Passwords no aparecen en argv/log/respuestas ni PGPASSWORD persistente; la superusuario no queda en bootstrap runtime.

Nunca reutilizar un cluster/directorio con datos, detener un servidor ajeno, sobrescribir raiz/configuracion ni inferir virginidad por una caida. Directorio de datos debe estar bajo estado privado/fuera del repo y no tener enlaces; puerto ocupado bloquea. Fallo detiene solo el cluster del intento, conserva diagnostico sanitizado/checkpoint y no emite sealed; no borra evidencia ni datos de otro intento. Estado parcial queda bloqueado para recuperacion supervisada, no reset automatico.

Runtime Local portable inicia ordenadamente su cluster firmado antes de API/workers, comprobando identidad del directorio/PID/puerto y usando pg_ctl con salida a archivos privados, no pipes heredados; externo no cambia. Plantillas nativas cubren dependencia PostgreSQL/API y fencing de mantenimiento. Upgrade puede seleccionar postgres/bin de la instalacion firmada, nunca los binarios/data del desarrollador. Pruebas de esta tarea solo simuladas/PG0, sin PG1/SQL real/initdb real ni tocar database/data/ocoteAppDatabase; las evidencias reales F7 anteriores no homologan automaticamente este incremento.

### Parametros Para Release Y Cliente

Desde la raiz fuente, con build Architect aprobado, el CLI tools.delivery package acepta --postgres-dir. release.sh/build-web.sh no aceptan esa bandera externa: al crear el ZIP usan database/postgres en su comando interno. El directorio indicado al CLI debe contener bin/lib/share aprobados del proveedor, no un cluster. El empaquetador lo lee, no ejecuta binarios PostgreSQL; revisar procedencia/licencias antes de distribuirlo.

```bash
PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery package --build dist/ocote-app/browser --postgres-dir database/postgres --output __RELEASE_NUEVO__.zip
```

Omitir --postgres-dir genera la variante sin runtime; no se autodetecta database/postgres. Cada archivo portable queda como componente file de CycloneDX con SHA256 exacto, ademas de1034 componentes lock; identidad por contenido no es version/procedencia homologada del proveedor. verify exige cobertura SBOM/manifest completa y el mismo proceso sign/verify-signature de seccion11. No copiar data/logs/backups/exports ni un lock de arranque;1583 rutas previas se retiraron del indice solo por autorizacion visible y .gitignore se reactivo, conservando disco.

El comando actual ocote-web-instalar.cmd gestiona confianza/estado/origen mediante perfil privado; ocote-cliente.cmd maestro solo delega y no se entrega solo. No agrega credenciales SQL en argumentos ni comandos initdb/pg_ctl libres. Despues de verificar/extraer el paquete por un bootstrap confiable, desde backend y para **un cliente nuevo autorizado**, el contrato del CLI directo sigue siendo:

```text
python -m tools.delivery setup --state "__ESTADO_NUEVO_PRIVADO_FUERA_DEL_RELEASE__" --origin "__ORIGEN_HTTPS_APROBADO__" --artifact "__RELEASE_NUEVO__.zip" --signature "__RELEASE_NUEVO__.zip.sig" --public-key "__ANCLA_INDEPENDIENTE__.pem" --behind-approved-proxy
python -m tools.delivery runtime --state "__MISMO_ESTADO_SELLADO__" --artifact "__RELEASE_NUEVO__.zip" --signature "__RELEASE_NUEVO__.zip.sig" --public-key "__ANCLA_INDEPENDIENTE__.pem" --behind-approved-proxy
```

--behind-approved-proxy solo cuando el proxy HTTPS ya esta aprobado/configurado; en otro caso usar --tls-cert/--tls-key privados aprobados, nunca HTTP publico o TLS bypass. El wrapper conserva log-file/port y demas parametros operativos existentes. El Wizard ofrece Local integrado y Externo/Nube; sin runtime incluido, Local permanece deshabilitado. Base fija ocoteAppDatabase en ambas rutas; el backend rechaza nombres alternativos/puertos no enteros/credenciales locales debiles o repetidas. Accion final Local Preparar e instalar crea todo el destino nuevo; password postgres se descarta, no se sella en runtime. Externo mantiene connection-tests/test_id y provision previa del DBA.

Datos por defecto **ESTADO_PRIVADO**/postgres-data, seleccion alternativa solo como descendiente nuevo de ese estado, sin enlaces ni contenido. No editar PG_VERSION/postmaster.pid ni borrar carpetas para reintentar: fallo queda bloqueado con diagnostico sanitizado y exige recuperacion supervisada. No parar cluster al finalizar una pasada worker: API y workers comparten el cluster propio de larga vida; las plantillas delegan el arranque sincronico al runtime firmado y no instalan un task PostgreSQL independiente.

upgrade conserva todos sus argumentos/confirmaciones de seccion10-11. --pg-bin ahora es opcional **solo si** el arbol actual extraido contiene PostgreSQL y coincide con el manifest del artefacto firmado; toma postgres/bin de ese arbol. Si no, exige --pg-bin aprobado explicito, sin fallback al checkout. No actualiza automaticamente el major PostgreSQL ni migra datos de un cluster preexistente. Gate local PG0 744/108 omitidas/Ruff/pip/Angular233/Architect aprobado; [acta27](03-estado-actual-y-roadmap.md#27-postgresql-portable-local-integrado-2026-11-27). Ningun comando de cliente de este bloque se ejecuto contra el desarrollador; homologacion real portable pendiente.

## 11. Etapa2 Release Engineering (2026-11-27)

**Herramientas implementadas/validadas localmente; no despliegue ni remediacion automatica.** [Acta26/auditoria](03-estado-actual-y-roadmap.md#26-etapa2-release-engineering-2026-11-27): PG0715/108 omitidas/Ruff/pip, SBOM1034 componentes, firma/verificacion efimera/tampering/reopen simulado/plantillas aprobados. Huellae9f86d9d8ac15baec7bcfde29c17b31c3c34f2c0151f0fa568e2d95bb801c89c, evidencia LOCALAPPDATA/OCOTE/release-engineering/e2776d22-9f7f-44bb-af62-d4749ef47a2d. Npm21 moderadas, Pythonsetuptools80.9.0 con1 aviso moderado y1 bajo unicos; locks sin cambios, excepciones2026-12-24 no renovadas. Resolver/aceptar riesgo con decision explicita antes de piloto; no afirmar paquete limpio por estar firmado.

### Comandos De Construccion Y Confianza

Desde la raiz fuente, PYTHONPATH=backend; en paquete autenticado/extraido, ejecutar desde backend con Python3.13.12 x64 aprobado. La clave privada pertenece a ingenieria de release y **no se entrega al servidor cliente**. Los siguientes valores **...** son campos obligatorios a reemplazar por el operador, no destinos/identidades ya aprobados. No ejecutar estos comandos de instalacion en el origen del desarrollador. Las pruebas de Etapa2 conservan su version historica; requisitos actuales en seccion17.

```text
python -m tools.delivery keygen --directory __DIRECTORIO_NUEVO_PRIVADO_FUERA_DEL_GIT_ROOT__
python -m tools.delivery sbom --output __SBOM_NUEVO__.cdx.json
python -m tools.delivery package --build __DIST_ARCHITECT__/browser --output __RELEASE__.zip
python -m tools.delivery sign __RELEASE__.zip --private-key __CUSTODIA__/signing-private.pem --signature __RELEASE__.zip.sig
python -m tools.delivery verify-signature __RELEASE__.zip --signature __RELEASE__.zip.sig --public-key __ANCLA_INDEPENDIENTE__/signing-public.pem
python -m tools.delivery operations-templates --output __DIRECTORIO_NUEVO_DE_PLANTILLAS__
```

package exige recibo Architect success/production y hashes exactos del dist; si hace falta regenerarlo, node backend/tools/delivery_build.cjs conserva budgets/typecheck. SBOM obligatorio y sus locks se cubren por manifest y firma. verify solo comprueba inventario/SHA; **verify-signature** exige clave publica explicita, verifica ademas Ed25519/ZIP exacto/manifest canonico. La clave embebida/fingerprint del archivo no es ancla de confianza. Verificar ancla por canal distinto y conservar el fingerprint aprobado; rotacion/revocacion de firma requiere procedimiento propio y no reemplaza raizDPAPI/JWT. Este keygen crea PKCS8 sin passphrase bajo ACL privada; para custodias reales TI debe aprobar proteccion del volumen/identidad/backup de clave o gestor de firma, nunca incorporarla a Git/ZIP/XML/log. Las pruebas usan pares efimeros y no acreditan firmante cliente.

### Procedimiento De Reapertura

1. Drenar escritores y completar upgrade firmado aprobado; guardar complete.json/backup verificado y state/maintenance.json bajo ACL privada. No usar recibos historicos sin MAC ni fabricar verified_at. Etapa2 original probo0011->0011; codigo actual admite0011->0012 y no-op0012 con preservacion/restore previo, sin autorizar su ejecucion por esta guia. Para instalacion312->313 tambien se aprueba el plan de interprete/verificador; no cambiar estado a mano.
2. Arrancar API nueva desde release firmado/estado sellado y workers bajo mantenimiento. El runtime distribuible nuevo responde503 a negocio mientras exista **state/maintenance.json**, pero permite health/live y health/ready monitor autenticado para probar componentes; el proxy tambien cerca escrituras. No bajar Secure/TLS ni quitar marker para probar ready. El marcador legacy backend/.local/maintenance.json sigue bloqueando ready; no se omite ni se borra como bypass, requiere contingencia de ese perfil.
3. Verificar origen HTTPS y CA real, instancia esperada y clave publica independiente. reopen lee bootstrap/raiz local existente (no captura), autentica recibo HMAC, SHA de marker/paquete/manifest, release/request_id/head/backup, GET live200/ready autenticado200 y cabeceras X-OCOTE-Instance/Head/Manifest. Cualquier fallo deja marcador; no SQL ni parada de procesos.
4. Reopen registra intent y despues archiva marker en el directorio de evidencia del upgrade/reopened-maintenance.json y emite reopen.json con operador/fecha/request_id/hash/salud. Mantener ambos directorios en el mismo volumen para rename atomico; si falla recibo final restaura marker y exige investigar. El proxy/supervisor debe observar ese marcador o aplicar su aprobacion de apertura solo tras recibo, no por una pantalla de login.

```text
python -m tools.delivery reopen --execute --state __ESTADO_PRIVADO__ --receipt __UPGRADE__/complete.json --maintenance __ESTADO_PRIVADO__/maintenance.json --expected-instance __UUID_INSTANCIA_SELLADA__ --origin __ORIGEN_HTTPS_APROBADO__ --ca-file __CA_PUBLICA__.crt --artifact __RELEASE__.zip --signature __RELEASE__.zip.sig --public-key __ANCLA_INDEPENDIENTE__/signing-public.pem --operator "__RESPONSABLE_APROBADO__"
```

### Operacion Windows Del Cliente

Plantillas reproducibles incluidas en operations/: api.task.xml.template (BootTrigger/restart-on-failure), recurrence/notifications/webhooks.task.xml.template (pasadas periodicas <=100/IgnoreNew/principal explicito), backup/restore-verify.task.xml.template y customer-profile.json.template. Importar **solo en Etapa3** con Task Scheduler nativo, cuenta dedicada/LeastPrivilege/logon batch/password introducida en UI segura, nunca en XML/CLI/chat. No SYSTEM, administrador interactivo o identidad del desarrollador. Completar horarios, limites ISO de ejecucion, paths, ancla y artefacto; no se instalan tareas por generar plantillas. El task de API ejecuta el runtime firmado, no uvicorn factory legacy con .env. Workers distribuidos derivan funciones historicas por AST/hashes sin entregar sus CLI de ensayo, usan solo ocote_runtime, head0011 y contexto de principal/reglas del servidor. No habilitar modulos/proveedores solo por registrar el task.

API usa --log-file en directorio privado, --log-max-bytes1MiB..100MiB y --log-files1..1000 para logging.handlers.RotatingFileHandler fijo. La plantilla propone10MiB y exige completar cantidad aprobada, con archivo/forwarding off-host y alertas de disco/errores; son logs tecnicos, no audit_events/historia/evidencia ni permiso de purga funcional. Event Log de Task Scheduler registra inicios/fallos y debe tener retencion/forwarding acordados. Tokens/DSN/cuerpos/credenciales no se incorporan a logs. Configurar vigilancia de health autenticado/TLS, ejecuciones atrasadas, backups vencidos y fallos de restore; plantilla no sustituye prueba de alerta real.

Backup/restore tasks invocan \***\*APPROVED_OPERATIONS_AGENT_EXE\*\*** y perfil privado/canal aprobado, no comandos SQL/shell libres ni el migrador como runtime. Su contrato/agente/destino off-host deben ser aprobados/homologados en el piloto; esta etapa no instala uno ni promete scheduler operativo por el XML. Cuenta/credencial backup de minimo privilegio y gestor de secretos definidos por TI, sin reutilizar la captura temporal de desarrollo. Preservar consistencia BD+evidencias+configuracion+raiz/epochs; cifrar/autenticar antes de salir del host, copiar ciphertext/metadatos/claves envueltas a UNC real fuera del dominio de fallo, comprobar SHA destino/ACL/recuperabilidad de claves. No confundir copiar un .dpapi con restaurar en otra cuenta/host: debe ensayarse custodia/recuperacion autorizada con titular y suplente independientes. No purgar historia/backups por reducir dias en una plantilla.

Restaurar periodicamente y por release en **ocote*f2_restore*<UUID>** o destino aislado aprobado por procedimiento nuevo (el registrador actual valida ese patron), con egress/schedulers inhibidos. Agente debe verificar schema/ACL/filas/historia/objetos/raiz/boveda y generar recibo restore_verified=true/instance/isolated_target_uuid/target_database/backup_sha256/encrypted_backup_sha256 y timestamps ISO con zona: recoverable_data_at, incident_at, restore_started_at, restore_finished_at. Nunca usar origen como destino. record-restore solo calcula diferencias de ese recibo, no ejecuta ni certifica el restore: RPO=incident_at-recoverable_data_at, RTO=restore_finished_at-restore_started_at. ObjetivosD06 86400s/14400s son metas aprobadas, no SLA; comparar y registrar incumplimientos/capacidad real.

```text
python -m tools.delivery record-restore --proof __RECIBO_RESTORE_VERIFICADO__.json --output __MEDICION_NUEVA__.json --rpo-goal 86400 --rto-goal 14400
```

### Etapa3 Piloto En Servidor Limpio

1. Obtener nueva autorizacion del host/ventana/modalidad/destinos y responsable; decidir remediacion o aceptacion de21 moderadas npm y2 avisos setuptools, con vencimiento y exposicion explicitos. Si se remedia, pedir permiso antes de cambiar locks/pin de build y reconstruir/repetir gates, no trasladar la excepcion local al cliente.
2. Aprobar identidad de firma/custodios y canal independiente del ancla publica. Firmar artefacto candidato exacto con clave real protegida fuera del repo; entregar ZIP/SIG/SBOM/fingerprint, sin privados. La firma de prueba de esta etapa no se promociona como identidad autorizada.
3. Preparar Windows x64/Python3.13.12/PG18 por TI y DBA, roles/base exacta/btree_gist/red/CA/cuotas, wheels offline Windows313 aprobadas por hashes, cuenta dedicada/ACL y perfil DPAPI persistente. Python y cryptography confiable antes de autenticar Web; desktop los incluye solo en el EXE aprobado. No init-dev del desarrollador, fallback local ni reusar cluster/secretos. Aprovisionar wheels separadas e instalar --no-index --find-links **WHEELHOUSE** --only-binary=:all: --require-hashes bajo cambio aprobado; no descargar dependencias al arrancar.
4. Verificar firma con ancla independiente antes de extraer en release nuevo; validar el arbol con el CLI del paquete. Configurar DNS/proxy/certificado HTTPS real/puerto interno y directorios persistentes separados (estado/logs/evidencias/backups). No confianza global o --ignore-certificate-errors. Completar contactos titular/suplente/referencias de aprobacion, sin datos demo.
5. Preparar las variables OCOTE_WEB_HOME/ORIGIN/PORT/BEHIND_PROXY y usar ocote-web-instalar.cmd instalar, segun seccion17; no pasarle banderas del CLI antiguo ni crear state anticipadamente. Usar la misma cuenta Windows aprobada para setup/runtime/workers. Emparejar/probar ambos roles/instalar codigo0012/no-op/admin elegido y comprobar bloqueo posterior en destino nuevo autorizado; conservar recibos. Nunca apuntar al ocoteAppDatabase del desarrollador. El acceso desktop utiliza su Wizard incluido, no CMD oculto.
6. Configurar funcionalidad real por admin/UI, sin seeds/autoactivacion, y ejecutar E2E navegador con certificado confiable/RBAC/CSRF/Web Locks/errores409 y flujos reales autorizados. Integraciones/ClamAV/almacenamiento/agente que se usen deben homologarse con pruebas positivas y negativas antes de cargas o datos reales.
7. Completar/importar tareas nativas, comprobar reboot/autorestart/worker maintenance/idempotencia/log rotation/alertas sin elevar runtime, backup cifrado off-host y restore aislado medido con ambos custodios; ensayar update firmado y reopen positivo/negativo conservando datos/raiz/historia. Cualquier fallo conserva mantenimiento/evidencia y exige contingencia aprobada, no reset o restore sobre origen.
8. Firmar acta de aceptacion cliente con version/commit/hash/ancla/instancia/modalidad/RPO-RTO medidos/proveedores/custodia/soporte y limites. Solo entonces considerar promocion productiva bajo autorizacion propia. Ninguno de esos pasos se ejecuta por el cierre local Etapa2.

Autorizacion nueva posterior al cierre F1-F12/F7; no revision adicional ni reensayo PG1, SQL administrativo, captura, alteracion del origen/servicios o PowerShell. Mantener0001-0011/scripts/logos/helpers f1-f12 y locks inmutables. Objetivo de esta etapa: herramientas verificables localmente y plantillas para un piloto separado, no ejecutar operacion cliente en este host.

Firma Ed25519 separada: payload canonico con SHA256 del ZIP exacto y del manifest canonico; identidad de clave por fingerprint publico, nunca confianza en clave incluida en el archivo de firma. verify-signature exige --public-key y --signature, verifica inventario completo y firma, rechaza ZIP/manifiesto/firma/clave alterados. Keygen solo directorio nuevo fuera del repositorio con ACL privada, sin overwrite; claves efimeras fuera del repo para pruebas. La firma de ensayo no identifica a una autoridad cliente ni acredita custodia real.

SBOM obligatorio sbom.cdx.json, CycloneDX JSON determinista desde requirements.lock y package-lock: componentes con ecosistema/nombre/version exacta/purl/hashes disponibles, sin timestamp o UUID aleatorio. Debe declarar tambien dependencias de desarrollo/build incluidas en el inventario, sin fingir que todas se ejecutan en runtime. SBOM y su origen quedan cubiertos por manifest y firma; validar estructura/determinismo/correlacion con locks sin cambiarlos.

Auditoria npm audit --json sin --fix y consulta del inventario Python fijado con herramientas existentes/servicio de avisos; no instalar paquetes. Guardar evidencia, fecha, fuentes, cobertura, severidades y fallos de red sin presentar incompletitud como cero vulnerabilidades. Contrastar21 moderadas historicas y excepciones2026-12-24: no prorrogarlas ni extrapolarlas a produccion. Remediaciones de locks son recomendaciones para autorizacion separada.

Reapertura es comando explicito, no un efecto lateral de upgrade: verificar instancia/recibo verified_pending_reopening/head/backup verificado/manifiesto/maintenance vinculados, salud live200 y ready autenticado200 con TLS validado y credencial solo en memoria; ninguna discrepancia retira mantenimiento. Registrar aprobacion/fecha/request_id y recibo auditable, sin SQL/admin ni instrucciones arbitrarias de proceso. El supervisor/proxy arranca componentes compatibles en mantenimiento antes de probar salud. Plantillas Windows de API/workers/backups off-host/restore medido/logs/custodia se generan sin instalarlas ni tocar servicios existentes; no incluir credenciales o destinos ficticios como configuracion operativa.

Gates de esta etapa: tests de firma positiva/tampering/clave incorrecta/SBOM/reopen, PG0 completo/Ruff/pip, ZIP-SBOM-firma efimera reproducible, nueve documentos/enlaces/anclas/fences/JSON/JSONC/diff y verificacion pasiva de protegidos/sellos/listeners. El piloto Etapa3 requiere host limpio/destinos/identidades/custodios aprobados y nuevas autorizaciones operativas, no usa ocoteAppDatabase del desarrollador.

**Bloque final F7 cerrado local/sintetico: Setup Wizard y distribucion in-house (2026-11-27).** [Acta final/evidencia](03-estado-actual-y-roadmap.md#cierre-local-del-bloque-final-f7-setup-y-distribucion-2026-11-27): revision03/huella69653b18/manifest SHA636bde8d... verificados sin cambios previos ni durante gates; residual exacto autorizado eliminado con owner/cluster/sesiones y sin FORCE. UUID1 aprobada/51.09s, PG1 completo802 aprobadas/0 fallidas/0 omitidas/12 advertencias/1117.23s. ZIP164 de6068263 bytes/SHA25607be417a9d00d5b3f1cab01514bb62b49bd1f487699338b92247b320d2839d9c realmente extraido/ejecutado: setup0011/no-op/admin/auditoria/DPAPI/sellado irreversible/bloqueo posterior, update0011->0011 con backup AES-GCM y restore UUID desde descifrado autenticado/catalogo-ACL-grants-boveda/preservacion de raiz-bootstrap-historia. Caso repetido en PG1, recibos/copias cifradas bajo441e6c67-9920-499b-b3eb-a423ae4c8d87. Todos los sellos revocados/UUID0/origen0011/72/12 y snapshot-seguridad-raiz intactos READ ONLY/sin source apply o reinicio; salud200/200/403/TLS/PIDs originales/8445 cerrado. Solo nueve documentos cambian despues; hashes finales separados, paquete probado no regenerado ni manifest reutilizable para administrar.0001-0011/helpers/scripts/logos/locks protegidos. Cierre no firma/host cliente ni homologacion de conectores/ClamAV/proveedores/custodia/off-host reales; requiere nueva autorizacion para cualquier otra administracion, no reabrir Wizard sobre origen ya sellado.

**F7 final: instalacion/update UUID aprobados, PG1 interrumpido; no cierre (2026-11-27).** [Acta vigente revision03](03-estado-actual-y-roadmap.md#f7-final-uuid-aprobado-pg1-interrumpido-por-timeout-y-revision03-2026-11-27): revision02/7e53 sin cambios durante ejecucion, UUID1/1/0 omitidas/50.72s valida paquete extraido/setup0011/no-op/admin/DPAPI/sellado/bloqueo/backup cifrado/restore real/preservacion. PG1 excedio1200s sin logs/JUnit finales, no aprobado; sellos revocados y1 UUID residual exacta pendiente de nueva captura (owner migrador/sesiones0), origen0011/72/12 intacto READ ONLY/salud200/200/403/PIDs conservados. Nueva revision03 solo driver/tests: presupuesto dentroTTL60min sin renovacion/reserva180s, logs privados directos, Job Object de hijos nuevos antes de reanudarlos y cleanup por nombre exacto aprobado o residuo creado por gate, sin FORCE/origen; identidad de cluster/owner/sesiones0 obligatorias, UUID previas no aprobadas bloquean. PG0694/108 omitidas/Ruff/pip, huella69653b18/230 archivos y manifest revision03 con pending_uuid_cleanup. No reintento/limpieza con captura anterior ni cierre/homologacion/firma del paquete por un gate parcial; requiere nueva confirmacion/captura visible ligada a revision03 para limpiar y reensayar.

**F7 final Corte2 bloqueado en boveda/correccion integral local validada (2026-11-27), no cierre.** [Acta25/revision02](03-estado-actual-y-roadmap.md#f7-final-corte2-bloqueado-en-boveda-y-correcciones-locales-2026-11-27): primer gate UUID1 fallo23.53s en upgrade tras instalacion0011/no-op/admin/sellado; no PG1 ni apply de origen. e.version inexistente corregida a e.secret_version/42703 demostrado READ ONLY; contexto de conexion ya no oculta excepciones de otras etapas. Restore se alimenta de descifrado autenticado del respaldo cifrado/contexto/hash, no del original plano; temporal privado se elimina en finally y corrupcion bloquea antes de pg_restore. Fixture ejecuta backend realmente extraido del ZIP aprobado, sin PGPASSWORD/DSN heredados ni passwords en argumentos, verifica estado sellado irreversible/raiz-bootstrap-historia preservados; JUnit impide aprobar un UUID omitido.40 focales/PG0686/108 omitidas/Ruff/pip aprobados; nuevo paquete determinista/manifiesto/licencias con huella7e53bbd8/230 archivos/revision-02, seis cambios propios/54 protegidos intactos. eb97/revision01 historicos, requieren nueva captura visible y confirmacion revision02 antes de repetir UUID/PG1; no reusar sellos ni declarar firmado/homologado el dry-run. Origen sellado0011/72/12/hashes completos de datos-seguridad preservados READ ONLY/UUID0/sellos0/API18636/UI24780 sin reinicio/8445 cerrado. Mantenimiento de un upgrade real sigue retenido hasta reapertura aprobada; este intento fallo antes de crearlo.

## 10. Bloque Final F7: Asistente Y Distribucion (2026-11-26)

**Corte1 tecnico implementado y validado localmente; Corte2 pendiente.** [Acta25/evidencia](03-estado-actual-y-roadmap.md#25-bloque-final-f7-corte1-2026-11-26): PG0679/108 omitidas/Ruff/pip/Angular230/Architect434.15kB/visual18-14-143 y dry-run reproducible/manifest/exclusiones aprobados. Huellaeb97bb06304c896a15b2404e92047ff31fb590c93a3303fb346c2b525a038590/230 archivos, nueve documentos por hashes separados; raiz privada4ab45c40-fa3c-4036-88a4-5d87de90df7b. Sin SQL/PG1/UUID/capturas/reinicios8000-8443 ni PowerShell.54 protegidos/API18636/UI24780/cero sellos y mantenimiento/8445 cerrado. No entrega cliente firmada/homologada ni cierre final F7.

Flujo implementado: capability inicial de un uso -> POST /setup/pair rota a sesion en memoria sin renovar15min -> POST /setup/connection-tests READ ONLY ambos roles/identidad/TLS/pin -> POST /setup/install con test_id y datos explicitos, lock/checkpoint irreversible/migracion0011/segunda corrida comparada/grants/admin/raiz-RSA-CSRF-DPAPI/CAS ledger -> sealed/revocacion/delegacion runtime -> /login. GET /setup/status sin secretos; API normal403 aun con BD inaccesible, estado desconocido/caida no habilita UI. Source de instalacion vacio tiene source_revision NULL/backup no aplicable; no aplica esa excepcion a upgrade. Codigo admin/migrador no se devuelve por GET ni queda en runtime. Instalacion fallida conserva installing y exige recuperacion fuera del wizard, no autoconexion a otro destino.

Comandos de ingenieria desde checkout: node backend/tools/delivery_build.cjs; PYTHONPATH=backend python -m tools.delivery package --output <ruta-nueva.zip>; verify <artefacto>. Scripts cliente install.cmd/start.cmd/update.cmd/dependencies.cmd; primero verificar SHA por canal de confianza/firma aprobada y extraer en release nuevo, Python3.12 y dependencias --require-hashes. Lanzador verifica arbol contra manifest, sirve frontend, requiere --tls-cert/--tls-key privados o --behind-approved-proxy explicito, siempre loopback y origen HTTPS; no cambia confianza global ni instala cluster/servicios. /instalacion es la vista del proceso bootstrap, nunca una ruta para reinicializar origen actual. Perfil runtime distingue local/gestionado y solo recibe password runtime, RSA/CSRF/health/CA/origen sellados; password migrador se descarta al terminar.

El empaquetador exige recibo Architect success/production y hashes exactos del dist; incluye licencias generadas, plantilla .env.example sin valores reales y manifiesto de todo payload. Soporte comparador puro se deriva por AST de funciones/constantes F1/F2/F8/F11 con hashes, sin empaquetar sus comandos de ensayo ni herramientas Corte2/visual/build. Verificador rechaza archivos prohibidos/adicionales/faltantes/duplicados/rutas/enlaces/manifiesto alterado. ZIP de Corte1 unsigned/dry-run, no inventa identidad de firma ni acredita emisor: firma/canal independiente/custodia reales siguen como puerta de entrega cliente.

Upgrade exige --execute/--writers-stopped/--operator/--trusted-sha256/--restore-database UUID/--pg-bin/--maintenance/--evidence nuevo. Credenciales capturadas por getpass en terminal local, nunca CLI args o SPA; TLS/pin conservados. Toma lock persistente/config lock/quietud, preserva raiz y snapshots, backup AES256-GCM con DEK envuelta y roundtrip, restore UUID real/comparador limitado/seguridad/grants/boveda, integridad/ledger CAS propio. Para0011->0011 no hay DDL nuevo; cualquier version futura no admitida bloquea. Mantenimiento queda retenido hasta reapertura aprobada/supervisor, sin matar servicios, bootstrap ni restore sobre origen. Dump plano solo transitorio privado durante pg_restore y se retira al verificar; fallo conserva evidencia privada/mantenimiento y requiere decision, no garantiza copia off-host/custodia DPAPI por el cifrado local.

Autorizacion expresa del titular posterior al cierre F1-F12: **Corte1 tecnico, sin administracion PostgreSQL**. No PG1/UUID/capturas ni acceso o reinicio de ocoteAppDatabase/servicios8000-8443/PowerShell. Corte2 solo tras gates y nueva decision/captura visible propia. El origen actual ya esta sellado en20261126_0011/72 tablas/12 releases terminales; nunca es instalacion virgen.0001-0011/helpers historicos/scripts/logos/locks permanecen inmutables. No se requieren tablas ni revision adicionales: checkpoints del instalador viven en directorio SO privado, y deployment_instances/users/audit_events/release_history existentes conservan sus contratos.

El proceso de bootstrap es separado del runtime y solo nace mediante comando explicito de instalacion en un directorio nuevo. Capacidad aleatoria temporal de15min en memoria, entregada al operador local sin URL/log/storage SPA; origen HTTPS exacto y cabecera de capacidad obligatorios en cada solicitud. La API normal responde403 a setup y jamas entra en modo instalacion por fallo de Settings/BD. Estados durables: prepared -> installing -> sealed; cualquier fallo posterior a installing queda bloqueado para recuperacion supervisada, nunca reabre el asistente. Sello SO existente, configuracion previa, directorio no vacio o cualquier objeto de aplicacion/esquema/usuario existente bloquean403/409; inaccesibilidad devuelve503, nunca significa vacio. Consultas de catalogo READ ONLY prueban ambos roles antes de persistir credenciales; tests vencen10min y se invalidan con cualquier cambio.

POST /api/v1/setup/connection-tests valida PG18/UTF8/nombre exacto/identidad/roles ocote_runtime y ocote_migrador separados, sin superusuario/BYPASSRLS/CREATEROLE/CREATEDB/membresias elevadas; runtime sin CREATE y migrador propietario del esquema, btree_gist previamente aprovisionada por DBA, PUBLIC sin CREATE. Local solo loopback; externo usa hostname/IP aprobada por operador, DNS fijado a esa IP, sslmode=verify-full y CA PEM valida sin clave privada, nunca downgrade TLS. GET /api/v1/setup/status y POST /api/v1/setup/install requieren capacidad/origen; install revalida el mismo destino bajo lock persistente, persiste installing antes de DDL, ejecuta Alembic0011/segunda corrida no-op, verifica grants/integridad y crea primer admin Argon2id con auditoria existente. Raiz AES-256-GCM/DPAPI por instancia, RSA3072/CSRF/origen y bootstrap por identidad con ACL privadas; no sobrescribir ni exponer secretos por GET. Cierre sealed irreversible/revoca capacidad; configuracion funcional pendiente se completa despues autenticando admin, sin seeds de negocio.

Paquete reproducible por allowlist: app backend/migraciones0001-0011/lock Python/licencias/runbooks/herramientas cliente nuevas y dist Angular de produccion acreditado mediante Architect success. ZIP con orden/timestamps/permisos estables, manifiesto exhaustivo SHA256/tamanos/head/plataforma; verificacion rechaza adicionales/faltantes/rutas inseguras/enlaces/duplicados y archivos prohibidos. Nunca incluir .venv/.env/.local/node_modules/database/data/database/backups/logs/tests/evidencias/credenciales/clave de firma; .env.example solo placeholders sin secretos. SHA256 autentica integridad, no emisor: firma separada y clave publica de confianza entregada por canal independiente antes de cliente, sin crear identidad de firma ficticia. Windows x64/Python3.12/PG18 son el objetivo inicial, no soporte universal ni cloud homologado.

Actualizador separado de instalacion, protocolo unico seccion7: validar paquete/origen0011/instancia/raiz/compatibilidad, lock persistente/mantenimiento sin escritores, backup automatico y restore UUID aislado con catalogo/ACL/grants/boveda/preservacion, luego upgrade/no-op/integridad/ledger y reapertura explicita. Esta entrega no tiene nuevo DDL:0011->0011 sigue requiriendo respaldo/restore. Nunca invocar setup/bootstrap-admin/regenerar secretos por upgrade; datos, configuracion, logos privados, historial/fotos y secretos permanecen fuera del directorio de releases. Fallo conserva mantenimiento/evidencia, sin restore sobre origen/--clean/stamp/downgrade automatico. Servicios no se instalan ni reinician silenciosamente; el operador controla el supervisor. Ensayo real y PG1 quedan preparados para Corte2, no ejecutados en Corte1.

**Release0011 aplicada y F12 cerrada local/sintetico (2026-11-26).** [Acta24 definitiva](03-estado-actual-y-roadmap.md#cierre-f12-tras-release0011-2026-11-26) sustituye los bloqueos/esperas historicos siguientes: nueva captura consumida/huella5c79247d de200 archivos intacta, UUID4 y PG1 completo753/0 fallidas antes de seccion7. Release0617294b-4ae0-4c81-b6a6-d13949467736 complete/succeeded/version2/F12_LOCAL_VERIFIED; before/recorded/terminal restaurados realmente en UUID con catalogo/ACL/seguridad/grants/boveda/preservacion, upgrade0011/no-op/CAS y controles finales aprobados. Solo driver retiro mantenimiento tras todos los gates; finally revoco F8-F12, cero UUID/constraints sin validar/sellos/mantenimiento confirmados por runtime READ ONLY/ROLLBACK. Head0011/72 tablas/12 terminales (11 succeeded/1 failed historico),67 anteriores preservadas/cinco nuevas vacias/raiz intacta. API18636/8000 y UI24780/8443 actualizadas sin PGPASSWORD, salud200/200/403 directa/proxy/main-rutas-lazy200/TLS estricto/certificado identico/8445 cerrado; confianza del navegador integrado pendiente sin bypass. Evidencia0197469f-1545-4f99-9f8a-de83547d4c35 e intentos anteriores preservados.0001-0011 inmutables/no repetir apply0011/gates/admin sin nueva autorizacion y captura propia; no reutilizar sellos. F8-F12 cerradas localmente, no homologacion cliente/AV/proveedores/agente/custodia/off-host; Wizard/empaquetador/firma/SBOM finales post-F12 siguen separados y requieren nueva autorizacion, no iniciados.

**F12 Corte2 bloqueado antes de PG1/release, correcciones locales integrales preparadas.** [Acta24/manifiesto](03-estado-actual-y-roadmap.md#f12-corte2-bloqueado-en-jsonb-y-correccion-integral-local-2026-11-26): gate2 aprobadas/2 fallidas por imports409/JSONB; no before/recorded/terminal/CAS/ledger F12, sellos revocados y API no drenada. Modelos SQL NULL corregidos sin relajar CHECK/alcance lider endurecido/diagnostico saneado,70 focales/PG0646/107 omitidas/Ruff/pip verdes. Nueva huella200 archivos con tests5c79247d/manifiesto1d212121-bf6a-4fae-9e14-79bfafa3d024, validar antes de captura nueva propia/confirmacion. Origen0010/67/11 terminales/cero UUID/tablas F12/raiz y protegidos intactos;0011 no aplicada en origen. Repetir gate completo antes de PG1/release seccion7, no renovar/reutilizar sellos ni falso cierre. F12 abierta/Wizard-empaquetador post-F12.

**F12 Corte2 bloqueado antes de PG1/release; correccion local de fixture lista.** [Acta24 vigente](03-estado-actual-y-roadmap.md#f12-corte2-bloqueado-en-fixture-y-corregido-localmente-2026-11-26): gate migration-protections1 caso real aprobado/3 errores405, driver detuvo/revoco F8-F12 sin drenar API ni aplicar0011. Sin before/recorded/terminal/CAS/ledger F12; origen0010/67 tablas/11 terminales/cero UUID y tablas F12/raiz intacta. Solo tests corregidos a PUT/versiones actuales, PG0640/107 omitidas/Ruff/pip aprobados; artefacto productivo/huella760c5e intactos/tests con hashes independientes. Nueva captura visible/confirmacion para repetir etapa completa antes de PG1 y release seccion7; no falso cierre ni renovacion/reintento silencioso. Evidencia c8f6479b-a146-499c-9e43-f29cbab519f6 preservada/Wizard-empaquetador post-F12.

**F12 Corte2 autorizado/preflight detenido, cluster recuperado; release pendiente.** [Acta24 vigente](03-estado-actual-y-roadmap.md#f12-preflight-de-corte2-y-recuperacion-puntual-pid27420-2026-11-26): fallo seguro antes de UUID/PG1/drenaje; PID27420 huerfano retirado solo tras autorizacion puntual/backup ACL privada/hash/doble revalidacion. init-dev/check y runtime READ ONLY posteriores confirman0010/67 tablas/11 terminales/cero UUID y tablas F12; huella760c5e/raiz intactas. Sellos F8-F12 revocados/sin mantenimiento/API-UI no reiniciadas/8445 cerrado. No before/recorded/terminal F12 ni CAS o0011 aplicados; no cierre F12. Esperar nueva captura visible propia/confirmacion para gates ordenados y release seccion7; excepcion PID consumida, no reutilizar ni renovar relevo. Wizard/empaquetador post-F12.

**F12 Corte1 implementado/validado localmente, sin release0011.** [Acta24 resultado/comando/evidencia](03-estado-actual-y-roadmap.md#f12-corte1-implementado-y-validado-localmente-2026-11-26): PG0639/107 omitidas/Ruff/pip/Angular224/build433.28kB con Architect success/visual34-78/contraste activo aprobados. Herramientas/tarea F12 preparadas con comparador/DDL/ACL/guardas/grants/boveda/CAS; no captura/admin/UUID/PG1/reinicio8000-8443 en Corte1. Cero sellos F8-F12/maintenance/builds/8445/protegidos y55 pins previos intactos; huella760c5e0007b61644ea77fa7778f92e99c6feabaa09711415f27e792d1dce3791. Nuevo sellado visible y confirmacion antes de ensayar Corte2; fallo detiene y conserva evidencia/mantenimiento, nunca repetir source0010 si0011 ya fue aplicada. Agente separado no instalado/homologado; retencion no purga historia. F8-F11 cerradas/F12 abierta/wizard-empaquetador in-house post-F12.

**F12 autorizada/Corte1 en curso, no release.** [Acta24](03-estado-actual-y-roadmap.md#24-f12-autorizada-en-dos-cortes-2026-11-26): revision0011 aditiva propuesta y herramientas F12 propias;67 tablas/datos/originales/revisiones0001-0010/helpers historicos intactos. Corte1 sin PG1/UUID/admin/captura/migracion sobre origen/reinicio8000-8443/PowerShell. Corte2 solo tras gates locales y nueva captura/confirmacion F12: ensayo UUID/no-op/protecciones, PG1 y despues release seccion7 con backups/restores aislados/ACL/guardas/DDL saneado/revocacion finally. Consola no ejecuta shell ni restore origen; agente separado/capacidad ausente falla cerrado, retencion no purga historia. Wizard/empaquetador in-house diferidos al cierre final post-F12.

**F11 cerrada local/sintetico mediante contingencia04.** [Acta23/evidencia definitiva](03-estado-actual-y-roadmap.md#cierre-f11-tras-recuperacion-intento04-2026-11-26): before sin upgrade/recorded/terminal restaurados y verificados con catalogos/ACL/grants/boveda/preservacion, CAS propio succeeded/complete/version2/F11_LOCAL_VERIFIED. Mantenimiento retirado por driver solo al finalizar/cero UUID y sellos/originales-01-02-03 intactos; head0010/67 tablas/11 releases terminales. API23412/8000 sin PGPASSWORD/salud200-200-403, HTTPS8443/bundle200 con certificado local validado/8445 cerrado; confianza del navegador integrado pendiente sin bypass ni cambio de SSL/Secure. No repetir0010/recover04 ni administracion sin nueva autorizacion/captura. F12 sin autorizacion y bloqueada/wizard-empaquetador posteriores a F12; cierre no equivale a homologacion cliente/proveedor.

**F11: preparacion integral04 con huella nueva, no ejecucion.** [Acta23/comando](03-estado-actual-y-roadmap.md#preparacion-f11-intento04-con-auditoria-integral-2026-11-26):167 pruebas/Ruff/pip aprobados, cuatro objetos conocidos corregidos y catalogo/dump/permisos/boveda auditados. Comparacion ACL/seguridad ampliada y TTL>=900s/catalogo/raiz antes de CAS; mantenimiento solo tras terminal/restores/grants/boveda/preservacion reales y revocacion finally. Huella bf0fd41e175df976518c349555078a2a807f90b80bf3d9f9f329bd66a085a9b4/directorio nuevo04, esperar captura visible/confirmacion. Sin otro bloqueo cosmetico confirmado, no garantia de cierre por pruebas locales. Origen/evidencias01-03 intactos/mantenimiento presente/cero sellos/F11 abierta/F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: contingencia03 ejecutada/bloqueada, no cierre.** [Acta23 vigente](03-estado-actual-y-roadmap.md#recuperacion-f11-intento03-bloqueada-en-indice-f8-2026-11-26): recorded rechazo uq_f8_local_kind; source_def/restored_def saneados muestran casts por elemento no habilitados en F8. Sin recorded-manifest/CAS/terminal/reapertura ni arranque API. Propia release validation/running/version1 en0010/67 tablas/11 releases; mantenimiento intacto/cero UUID y sellos/originales preservados, evidencia04f9103b-6896-44ce-8b8a-ea1004646579. Seccion7 impide reapertura tras fallo; no ampliar huella/reglas o reintentar sin nueva decision/validacion/captura. F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: preparacion03 local con nueva huella, no ejecucion.** [Acta23/comando](03-estado-actual-y-roadmap.md#preparacion-f11-intento03-con-diagnostico-ddl-2026-11-26):135 pruebas/Ruff/pip aprobados; comparador limitado al array constante del indice F11 y pares DDL saneados ante error. Dump/catalogo coinciden pero no recuperan el DDL fallido02; un restore real sigue pendiente. Huella8f91cc1fe86fbfd41f1142c4fb65cb97314d135f7bd77c50e68938835d6c3339/directorio nuevo03; conservar01/02/originales. Sin retirar mantenimiento/API/admin antes de nueva captura visible y confirmacion. Seccion7 y revocacion finally/controles de preservacion intactos;0010 inmutable/F11 abierta/F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: contingencia02 ejecutada/bloqueada, no cierre.** [Acta23 vigente](03-estado-actual-y-roadmap.md#recuperacion-f11-intento02-bloqueada-en-indice-2026-11-26): before restaurado sin upgrade; recorded rechazo RESTORED_INDEX_DEFINITION_DIFFERS/uq_f11_provider_name_scope, sin recorded-manifest/CAS/terminal. Propia release sigue validation/running/version1 en0010/67 tablas/11 releases; mantenimiento intacto/API8000 detenida/cero UUID y sellos confirmados tras finally. Evidencia03efc9a4-283a-4564-8fde-ca38b62bbde8 y originales intactos. Seccion7 impide reapertura tras fallo; no ampliar equivalencias/huella o marcar exito sin nueva decision/evidencia/validacion/captura. F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: comparador corregido/validado localmente, recovery aun pendiente.** [Acta23 y nuevo comando02](03-estado-actual-y-roadmap.md#comparador-f11-corregido-y-validado-localmente-2026-11-26):96 pruebas/Ruff aprobados; equivalencia literal acotada de arrays mas catalogo/funciones/guardas estrictos. Nueva huella registrada sin alterar manifiestos originales; limite del snapshot restaurado historico explicito. Cero sellos F8-F11/mantenimiento intacto/API8000 detenida; sin escrituras/restores/reapertura ni nueva captura. Esperar entrada visible/confirmacion del titular antes de recovery y seguir seccion7, sin reaplicar0010; F11 abierta/F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: contingencia ejecutada y bloqueada, no cierre.** [Acta23](03-estado-actual-y-roadmap.md#recuperacion-f11-bloqueada-en-recorded-2026-11-26): before0009 restaurado sin upgrade; recorded pg_restore completo pero snapshot_compare rechazo indexes/triggers, sin recorded-manifest/CAS/terminal. Propia release sigue validation/running/version1 sobre0010/67 tablas/11 releases; mantenimiento presente/API8000 detenida/cero UUID y sellos tras finally comprobados. Evidencia854afd3d-5167-44f0-8b13-ac72fcd34240 y originales intactos. Seccion7 impide reapertura tras este fallo: no marcar succeeded ni retirar mantenimiento manualmente. Nueva decision antes de cambiar comparador/huella y nueva captura antes de administrar; F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: contingencia preparada/no ejecutada.** [Acta23 y comando](03-estado-actual-y-roadmap.md#preparacion-de-contingencia-f11-sin-ejecucion-2026-11-26):59 pruebas locales/Ruff focal aprobados. Modo propio para reanudar exclusivamente intento running/version1 en0010 sin Alembic, con evidencia original fijada y nuevos restores reales before/recorded/terminal, CAS y mantenimiento hasta todos los checks; revocacion finally F8-F11. No se ejecuto SQL/captura/UUID/recovery ni apertura; causa exacta original aun pendiente. Mantenimiento presente/API8000 detenida/sellos ausentes; UUID0 es ultimo conteo, no nuevo. Exigir decision de ejecucion/captura visible nuevas, sin repetir0010 ni reescribir terminales. F11 abierta/F12 bloqueada.

**F11: release bloqueada tras aplicar0010 (2026-11-26), no cierre.** [Acta23](03-estado-actual-y-roadmap.md#release-f11-bloqueada-tras-aplicar0010-2026-11-26): UUID2/26.99s y PG1536/0 fallidas/918.73s precedieron drenaje y release2fa9dc8d-7028-4f24-8000-f468897b0bb4. Backup before/restore UUID con upgrade/boveda aprobados; migracion/no-op/preservacion comprobados antes del ledger, fallo RuntimeError durante recorded. Origen0010/67 tablas/11 releases; propia validation/running/version1, **mantenimiento conservado/API8000 detenida**, cero UUID/sellos F8-F11 por finally/verificacion. recorded.dump legible no acredita restore, terminal no alcanzado. No completar ledger/reabrir manualmente ni repetir source0009;0010 ya inmutable. Contingencia de seccion7 requiere decision explicita/nueva captura y recuperacion registrada sobre0010/intento running, preservando toda evidencia. Sustituye estados inferiores; F8-F10 cerradas/F12 bloqueada/wizard-empaquetador despues de F12, sin homologacion ni paquete cliente.

**F11: release no iniciada, correcciones locales aprobadas (2026-11-26).** [Acta23](03-estado-actual-y-roadmap.md#pg1-f11-bloqueado-y-correcciones-locales-2026-11-26) sustituye resumenes inferiores en lo actualizado. UUID2 aprobadas/28.41s; PG1 previo528/7 fallidas/865.64s, release_started=false/sin drenaje/reinicio y revocacion finally F8-F11. Correcciones locales de fixtures y CHECK cerrado de auditoria solo en0010 no aplicada; PG0 completo433/103 omitidas/12 advertencias/15.44s, Ruff/pip/diff aprobados. Sellos/mantenimiento/index.lock/perfiles F11 ausentes y evidencia conservada; sin nuevas conexiones PG ni servicios. Ultimo origen0009/58 tablas/10 releases,0010 sin aplicar/67 proyectadas. Nueva captura visible propia/TTL60min antes de repetir UUID/PG1; solo ambos verdes permiten drenaje/release/backups-restores segun seccion7 y revocacion finally, sin renovacion/reutilizacion. F8-F10 cerradas/F11 abierta/F12 bloqueada/wizard-empaquetador despues de F12; sin homologacion cliente.

**F11 parcial en codigo (2026-11-26), no migrada/cerrada.** [Acta23](03-estado-actual-y-roadmap.md#23-f11-autorizada-inicio-y-dependencias): backend/API/worker y UI21 presentes. Evidencia previa PG0:406 aprobadas/94 omitidas,152 F11 focales, Angular213/213/build432.79kB/Ruff/pip aprobados. Driver visual reparado:68 capturas1280/360 CSS/142 peticiones API interceptadas/cero errores/8445 cerrado. Flags no habilitables; compatibilidad workers previos0010/herramientas/gates/semantica PG pendientes.0010/nueve tablas sin aplicar/67 proyectadas; F8/F9/F10 cerradas/origen conocido20261126_0009/58 tablas/10 releases. Excepcion Python conserva47 pins/ocho adiciones con hashes; archivos protegidos intactos, no artefacto0010/worker contra0009. Paso limitado a driver/nueve documentos, sin BD real/captura administrativa/UUID/PG1/release/reinicio8000-8443. Seccion7 intacta: todos los gates antes de nueva captura privada F11 visible/DPAPI/TTL60min, UUID/no-op/protecciones/PG1 y solo despues drenaje/release/backups-restores; revocacion finally sin reutilizar/renovar sellos. No administracion F11/paquete/homologacion; F12 bloqueada/Setup Wizard y empaquetador in-house posteriores a F12.

**F10 cerrada local/sintetico (2026-11-26).** UUID0008->0009/no-op/protecciones2 aprobadas/12.32s y PG1 final346 aprobadas/0 fallidas/776.26s precedieron drenaje nativo verificado/release2dba12c3-8b0e-4ea5-95c0-99857261562f. Protocolo seccion7: lock/mantenimiento sin escritores, tres backups/restores UUID con boveda/ACL/no-op/grants minimos,0009 aplicada, ledger succeeded/complete/version2 y datos/raiz/historia preservados. Head0009/58 tablas/10 releases terminales, ocho tablas nuevas vacias/sin seeds, cero UUID/sin mantenimiento y sellos F8/F9/F10 revocados/ausentes. API8000 sin PGPASSWORD live/ready200/403 sin token; Angular21/F10 https://localhost:8443/proxy200/bundle/chunks comprobados,8445 cerrado, SSL/AUTH_ORIGIN/Secure intactos. [Acta22 cierre](03-estado-actual-y-roadmap.md#cierre-f10-tras-la-release0009) conserva hashes/evidencia;0001..0009 inmutables, no repetir apply0009 ni UUID/admin sin nueva autorizacion/captura explicita. Estados F10 inferiores anteriores historicos; no paquete cliente ni homologacion proveedor/custodia/ClamAV. F11..F12 bloqueadas y Setup Wizard/empaquetador in-house posterior a F12.

**Release F10 no iniciada por gate PG1 fallido:** UUID/no-op/protecciones2 aprobadas y PG1:342 aprobadas/3 fallidas/881.35s, release_started=false. No drenaje/aplicacion0009/backups de release; origen verificado0008/50 tablas/9 releases/cero UUID/sin mantenimiento. Relevos F8/F9/F10 revocados/ausentes; API anterior live/ready200 y ready403 sin token. Tres correcciones locales sin ampliar grants ni modificar revisiones aplicadas, PG0 actualizado252/94/Ruff/pip limpios; PG1/release corregidos requieren nueva captura visible F10 explicita, nunca reintento o renovacion silenciosos. [Acta22](03-estado-actual-y-roadmap.md#ensayo-postgresql-f10-bloqueado-antes-de-release) gobierna; F10 abierta/no cerrada y estados inferiores anteriores historicos en lo sustituido. F11..F12 bloqueadas y Setup Wizard/empaquetador in-house posterior a F12.

**F10 lista para gates PG, no liberada:** codigo0009/backend/API/Angular/worker y herramientas propias f10 implementados; PG0:251/94 omitidas/Ruff/pip, Angular192/192/build431.22kB y visual38 sintetico aprobados. `tools.f10_local final-gates` requiere captura nueva visible F10/DPAPI propio/60min: UUID0008->0009/no-op/protecciones, PG1 completo, drenaje nativo y `tools.f10_release` con tres backups/restores/grants/boveda/preservacion; revocacion F8/F9/F10 en finally. Ninguna etapa PG ni release ejecutada; origen conocido0008/50 tablas/9 releases. No ejecutar release suelta ni repetir apply0008; fallo conserva mantenimiento/evidencia sin restore/PID manual/reintento silencioso. [Acta22](03-estado-actual-y-roadmap.md#avance-tecnico-f10-previo-a-administracion) contiene resultados/limites. Sin paquete cliente/firma/SBOM, proveedores reales ni wizard/empaquetador antes de F12.

**F10 autorizada/en curso (2026-11-26), no cerrada ni migrada.**0009 aditiva propuesta posterior a0008/ocho tablas sin seeds; F8/F9 cerradas y origen0008/50 tablas/9 releases preservados. SMTP/Slack/Teams/Telegram/bandeja/preferencias/feeds firmados segun SDD/acta22. Gate administrativo solo tras validaciones y nueva captura privada F10/contexto propio/60min: UUID0008->0009/no-op/protecciones, PG1 y release propia con lock/mantenimiento/backups/restores/grants/boveda/preservacion segun seccion7; revocacion finally sin renovar silenciosamente/reutilizar F8-F9. No repetir apply0008 ni usar runtime como admin. F11..F12 bloqueadas, wizard/empaquetador/firma/SBOM despues de F12; referencias inferiores a bloqueo F10 historicas. No homologacion por mocks ni proveedor real inventado.

**F9 cerrada local/sintetico (2026-11-26).** UUID0007->0008->no-op/preservacion/protecciones2 aprobadas/13.01s y PG1 final294 aprobadas/0 fallidas/528.27s, una advertencia conocida. Release bf0b4ae8-d7c4-41d4-aeaf-41f64cc19723 aplicada mediante seccion7: lock/mantenimiento/backups before-recorded-terminal/restores UUID con ACL/no-op/grants/boveda/preservacion y reapertura tras exito. Head0008/50 tablas/9 releases terminales,18 tablas nuevas vacias/sin seeds y datos previos preservados; cero UUID/sin mantenimiento, ambos sellos revocados/ausentes. API8000 live/ready200 y Angular21/F9 https://localhost:8443/proxy ready200/bundle comprobado,8445 cerrado; arranque sin PGPASSWORD y AUTH_ORIGIN/SSL/Secure intactos. PG0 previo210/84/Ruff/pip y Angular186/build/visual38 conservados.0008 inmutable, no repetir apply ni administracion sin nueva autorizacion/captura privada explicita. Evidencia4b8ff633-7a73-43f3-af0e-cfb7c29c7b2c/acta21; pendientes/resultados inferiores anteriores son historicos. No paquete cliente/homologacion; F10..F12 bloqueadas y wizard/empaquetador/firma/SBOM despues de F12.

**Drenaje F9 nativo verificado, release pendiente:** f9_local sustituye PowerShell por TCP/handles Win32, validacion estricta del checkout y reconsulta antes de terminar/esperar proceso. Nueve pruebas/Ruff/propiedad API real aprobados sin detener origen; PG0 actualizado207/84. Preflight inicial rechazo factory relativo/revoco ambos relevos antes de PG1; nueva captura privada explicita necesaria. No cambiar politica ni renovar silenciosamente. Preview8445 cerrado; PG1/release pendientes, seccion7 conserva autoridad.

**F9 autorizada/en curso, no cerrada:** [acta F9](03-estado-actual-y-roadmap.md#21-f9-autorizada-ejecucion-en-curso). Codigo0008/18 tablas nuevas/backend/API/Angular y drivers propios implementados, no release aplicada ni paquete cliente. PG0:198 aprobadas/84 omitidas, Ruff/pip limpios; Angular186/186/build421.93kB iniciales y visual38 capturas1280/360 CSS aprobados no sustituyen PostgreSQL ni seccion7. Unica captura privada final pendiente en tarea F9/DPAPI60min: f9_local final-gates ejecuta primero UUID0007->0008->no-op/protecciones, despues PG1; solo tras exito drena API verificada y f9_release aplica lock/mantenimiento/backups/restores UUID con ACL/no-op/grants/boveda/preservacion. Fallo conserva mantenimiento/evidencia, sin renovacion silenciosa; revocacion de ambos relevos en finally. El primer ensayo fallo antes de conexion administrativa, snapshots identicos y relevos ausentes. Origen conocido0007/32 tablas/8 releases/raiz preservados. Sin seeds/dependencias nuevas; F8 cerrada, F10..F12 bloqueadas y wizard/empaquetador/firma/SBOM despues de F12.

**F8 cerrada local/sintetico:** [acta20](03-estado-actual-y-roadmap.md#estado-f8-tras-la-release0007),0007 aplicada/32 tablas/8 releases terminales; **PG1 final223 aprobadas/0 fallidas**,596.53s/una advertencia conocida. Flush del reset validado sin commits adicionales/DDL; PG0 previo147/76 omitidas y Ruff/pip aprobados, Angular175/build/visual1280-360 CSS previos conservados.32 tablas/configuracion/instancia/raiz y codigo durante PG1 intactos, cero UUID restantes; live/ready/8443 en200. Relevo revocado inmediatamente y ausente; otros UUID/admin requieren nueva autorizacion/captura privada visible.0001..0007 inmutables, no repetir apply ni inicializar raiz. Seccion7 conserva autoridad del protocolo. Wizard/empaquetador/firma/SBOM in-house despues de F12, resto F9..F12 no autorizado. Custodia/proveedores/ClamAV reales pendientes, cargas cerradas; no paquete ni homologacion cliente. Referencias F7/F6 siguientes historicas.

La [herramienta F8](../backend/tools/f8_release.py) dreno API/escritores, bloqueo/mantenimiento, backup+restore UUID0006->0007/no-op/verificacion de secretos antes de DDL, preservacion por proyeccion de todas las columnas anteriores y grants minimos. Aplicada0007, el restore recorded se detuvo por diferencias textuales de casts en uq_f8_local_kind: no se elimino mantenimiento ni evidencia. Resume verifico mismo intento/head/running, originales/raiz y equivalencia estructurada de indice/tabla de verdad completa sobre kinds permitidos; sin repetir migracion. Restores resumed/terminal y secretos verificados; release propia succeeded a2026-11-26T00:40:41Z, mantenimiento retirado al final. Intento9ed8372f-72db-44e4-8829-0410973a8dce/requesta3b81ffc-da7d-4331-9e67-c6171be92491, evidencia LOCALAPPDATA/OCOTE/f8-releases/f8-<attempt>. La incidencia no se oculta ni se presenta como primer intento limpio.

La raiz DPAPI previa331b3cce-401c-468e-b1c8-3b0ede344fc8 fue preservada, no reemplazada. Ajustes finales de blocklist offline NCSC/reautenticacion/paginacion/flush posteriores al manifiesto de release, validados por PG1 final223 aprobadas; no se presentan como parte del manifiesto anterior ni paquete firmado inmutable. Assets/licencias oficiales y NCSC/SecLists fijados/reproducibles, Python lock solo Pillow13.0.0 autorizado. Ni backups locales ni pruebas sinteticas de S3 SigV4/Azure Shared Key acreditan off-host/otro usuario-equipo/nube/firma/ClamAV real. Configuracion/custodia reales siguen pendientes y cargas cerradas; no inventar endpoints/contactos/aceptacion ni relajar fail-closed. Vigencia actual de activacion de proveedor10min sustituye15min F7 historicos.

Estado vigente: [incremento F7 acotado completado local/sintetico](03-estado-actual-y-roadmap.md#cierre-del-incremento-f7-acotado), head0006/26 tablas/siete releases, preservacion y tres restores aprobados; no paquete ni entrega cliente homologada. PG0:105/73 omitidas, PG1:178, Angular171/build/visual1280-360 CSS/Ruff/pip aprobados. API live/ready200 y relevo administrativo eliminado. Boveda/custodia/salud/proveedores BD/API/UI disponibles, sin custodios/proveedores precargados y cargas cerradas. **Setup Wizard e instalador/empaquetador/firma/SBOM in-house diferidos al cierre final posterior a branding/F8..F12**, sin autorizar esas fases. Este diferimiento sustituye solo su secuencia/DoD historicos, no elimina puertas de entrega cliente ni permite afirmar paquete disponible. Seccion7 sigue unica fuente del protocolo. Autor unico local no es suplente de cliente; contactos completos no acreditan capacitacion, recuperacion ni ClamAV real. Los textos F6/doc-only/F7 bloqueada siguientes son antecedentes donde contradigan esta acta.

Release acotada aplicada con [herramienta F7 nueva](../backend/tools/f7_release.py), sin modificar0001..0005 ni tools F1-F6: API detenida/lock/mantenimiento, backup+restore UUID/upgrade0005->0006/no-op bloqueantes antes de DDL origen, preservacion semantica de filas/esquema previos, root DPAPI nueva independiente y restores recorded/terminal con copia DPAPI; release propia terminal succeeded.0006 queda inmutable. Restore de secreto sintetico cifrado se ensayo adicionalmente en UUID, sin introducirlo en origen. El manifiesto/evidencia local no es paquete firmado, SBOM, copia off-host ni recuperacion entre cuentas/equipos. Claves JWT/CSRF/health/PG existentes no se sustituyeron. Custodia operativa cliente y configuracion real de almacenamiento/ClamAV siguen pendientes; no inventar aceptaciones ni purgar datos. El contrato de wizard/instalador de seccion9 queda expresamente futuro para cierre final posterior a F8..F12.

Version documental: 2.1 con F6 local del2026-11-25. Especificacion objetivo, NO instalador/despliegue certificado. Backend/UI F6 implementados/migrados local/sintetico con exports internos; cierre operativo F5/aceptacion/configuracion y ClamAV reales pendientes. Sin paquete firmado/ocote-admin/actualizador cliente ni F7 autorizado. Seccion9 amplia entrega empresarial futura sin archivos operativos; no migracion ejecutada. [Estado/excepciones/evidencia F6](03-estado-actual-y-roadmap.md#17-analitica-evaluaciones-y-exports-f6-local-2026-11-25). El ensayo local no homologa protocolo cliente ni produccion/nube.

## 1. Autoridad, alcance y modalidades

Leer [SDD](01-spec-driven-development.md), [arquitectura/modelo](02-arquitectura.md), [roadmap](03-estado-actual-y-roadmap.md) y [entorno de desarrollo](04-entorno-y-portabilidad.md). Este documento es fuente unica del protocolo de entrega/actualizacion del cliente; la guia 04 conserva el arranque portable de desarrollo. Reglas y permisos no cambian por modalidad.

| Modalidad objetivo | Topologia                                                                                                 | Condicion de soporte                                                                     |
| ------------------ | --------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| A local            | Proxy HTTPS, SPA compilada, FastAPI y PostgreSQL 18 portable Windows o contenedor con volumen persistente | SO/arquitectura, distribucion/minor PG, gestor de servicios y disco homologados en F1/F7 |
| B gestionada       | Proxy/SPA/API en host aprobado y PostgreSQL 18 remoto/gestionado por red privada                          | Proveedor, region, TLS/CA, extension, limites, backup y restore homologados en F1/F7     |

Ninguna incluye BD dentro de Angular ni acceso SQL desde el navegador. Nube no exige llevar frontend/API a nube ni usar multiples origenes. Solo HTTPS publico; servicios y BD privados. Un despliegue puede ser offline respecto a Internet si distribuye dependencias/certificados/actualizaciones de seguridad por canal autorizado.

Estado vigente segun acta F6: PG18.4 Windows local/head20261125_0005,19 tablas dominio/20 contando Alembic y seis releases terminales; datos operativos/bootstrap/configuracion previos conservados, evidencia/evaluaciones/items vacios al cierre. Roles separados y backup/restore/migracion/no-op F6 registrados, CREATE temporal revocado. No homologa cliente/contenedor/otro SO/nube/perdida de host; protocolo cliente es contrato y esta tarea no reconecta BD.

F4 aporta UI/sesion/admin/operacion; F5 Kanban/Timeline/evidencia y F6 analitica/evaluaciones/exports internos. Cinco revisiones0001..0005 y herramientas de sus evidencias permanecen inmutables. Bundle con fuentes/licencias locales, proxy HTTPS autofirmado solo loopback. Operador configura explicitamente, sin defaults/demos; pruebas de navegador/scanner sinteticos no equivalen a aceptacion ni antivirus real. F5 conserva raiz privada/ClamAV reales pendientes/cargas cerradas y cierre operativo pendiente. Solo evolucion documental F7..F12, sin desarrollo ni ampliacion de exposicion autorizados.

## 2. Paquete de cliente reproducible

Repositorio fuente y paquete distribuible son distintos. CI construira desde commit/lock revisados, sin depender de node_modules o .venv del desarrollador. Angular permanece en raiz del repo; el artefacto separa componentes sin mover su fuente.

| Contenido objetivo        | Requisito                                                                                                                                                                                                             |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| frontend/                 | Solo salida Angular de build produccion verificada; assets/fonts licenciados y locales, sin secretos ni sourcemaps publicos no aprobados                                                                              |
| backend/                  | Paquete Python/app, pyproject y lock, Alembic/env/versions, seeds y herramienta administrativa versionados; sin .venv copiada                                                                                         |
| runtime/ o imagenes       | Wheels/dependencias Python 3.12 por SO/arquitectura o imagenes fijadas por digest; no reutilizar wheels Windows en Linux                                                                                              |
| deploy/                   | Plantillas proxy/TLS, servicio o contenedores/volumenes, healthchecks y configuracion sin secretos; instalacion sin privilegios excesivos                                                                             |
| manifest.json y firma     | Version app, commit, hashes, destino/SO, revisiones origen/destino, dependencias, esquema/config y compatibilidad; firma verificable por clave confiable externa                                                      |
| SBOM/licencias            | Inventario de dependencias, procedencia, licencias y avisos de redistribucion; incluir PostgreSQL solo si distribucion/legal lo aprueban                                                                              |
| contrato de configuracion | Registry tipado/esquema de BD y asistente; sin .env/YAML operativo para cliente. Bootstrap conexion/sellado generado por instalador; claves/CA materializadas automaticamente bajo ACL cuando dependencia lo requiera |
| docs/ y evidencia         | Manuales, checklist de instalacion/upgrade/restore, pruebas de release, cambios/riesgos y soporte; sin datos de cliente                                                                                               |

Excluir .git, node_modules, .venv, caches, data/logs/backups, evidencias privadas, dumps, .env, passwords, claves JWT/TLS, certificados privados y tokens. Nunca distribuir cluster del desarrollador ni credencial publica holamundo. Binarios PG se obtienen por canal aprobado o paquete opcional separado y verificado, no se extraen del checkout local.

Build futuro: npm ci y npm run build con lock revisado, Python con lock y hashes, tests unitarios/integracion/contrato, SAST/analisis de dependencias y SBOM, escaneo de secretos y empaquetado. Node/npm son herramientas de construccion, no runtime obligatorio del cliente. Python debe estar instalado o incluido como runtime/imagen aprobado; no instalar paquetes desde Internet al arrancar. Resolver D07 antes de certificar Angular 18; un build exitoso no demuestra soporte de seguridad.

Ejemplo de estructura del manifest, ilustrativo y no una release publicada (hashes/revisiones deben reemplazarse en el build):

```json
{
  "application": "OCOTE",
  "application_version": "0.1.0",
  "commit": "<commit-inmutable>",
  "target": "windows-x64",
  "python": "3.12",
  "postgresql_major": 18,
  "database_name": "ocoteAppDatabase",
  "compatible_source_revisions": [null, "<revision-origen>"],
  "target_revision": "<head-unica>",
  "settings_schema_version": 1,
  "seed_version": "<version>",
  "files": [{ "path": "backend/package.whl", "sha256": "<sha256>" }],
  "contingency_runbook": "docs/05-paquetizacion-instalacion-y-actualizaciones.md"
}
```

Cada archivo/digest se verifica contra manifest firmado, firma contra clave de confianza aprovisionada por canal distinto. Un checksum adjunto a un paquete no autentica por si solo al emisor. Conservar artefactos anterior/nuevo inmutables fuera de datos persistentes. SemVer de aplicacion no sustituye revision Alembic ni compatibilidad de datos.

## 3. Preflight comun y responsabilidades

Gerencia aprueba D01-D04/D08; seguridad/legal D05; TI/operacion D06/D07 con lider tecnico. Registrar nombres, fechas y evidencia, no firmas ficticias. Antes de instalar: hardware/capacidad, SO, zona IANA, nombre organizacion, DNS/origen HTTPS, responsables, region/residencia, politicas de retencion, RPO/RTO y plan de soporte. La base F1 de seccion 3.1 no sustituye esas aprobaciones productivas ni constituye un SLA.

- Verificar firma/checksums, version/destino, espacio para paquete+backup+restore aislado+backfill, acceso a secretos y conectividad. Registrar identidad del cliente/instancia/base exacta, nunca inferir por nombre solamente; operador confirma endpoint y entorno.
- Identidad SO dedicada para API y ACL privadas; PostgreSQL separado cuando corresponda. Puertos API/BD privados; proxy unico origen y SPA fallback solo fuera de /api. DNS, TLS valido, NTP, disco y alertas habilitados.
- Provisionar rol propietario sin login si procede, rol migrador con DDL acotado al esquema de app, rol runtime sin DDL/superusuario/creacion de extensiones y permisos minimos de backup/operacion probados. Retirar CREATE de PUBLIC en esquema aplicativo. Ningun navegador/usuario de negocio recibe credencial SQL. RLS no se presume implementada: API es unica entrada runtime y aplica politicas.
- Provisionar secretos unicos por entorno y rol por canal seguro, no argumentos de CLI/historial ni chat: prompt protegido, descriptor o gestor de secretos/archivo con ACL. DSN runtime y migracion separados, passwords SCRAM donde aplique, claves RS256/JWT y TLS con rotacion. No .env servido por proxy ni valores por defecto productivos.
- Comprobar PostgreSQL 18 y minor homologada, encoding UTF8, timezone tecnica UTC, permisos, btree_gist y limites. Nombre exacto ocoteAppDatabase; alta administrativa autorizada con identificador correctamente citado, sin renombrar/copiar/borrar ocote u otras bases. No crear base alternativa para sortear errores.
- Mantenimiento sin escritores para instalar/actualizar esquema; un solo operador/herramienta mantiene lock persistente. Preflight sin cambios por defecto; inicializar/aprovisionar requiere confirmacion explicita del destino vacio. Nunca initdb como reparacion de una falla.

Interfaz administrativa propuesta, NO ejecutable actualmente: ocote-admin preflight (solo verifica), install (alta sobre destino vacio confirmado), upgrade (seccion 7), verify (revision/integridad/smoke), bootstrap-admin (primer usuario) y restore-verify (solo destino aislado aprobado). Cada accion debe fallar cerrada, retornar codigo no cero, request_id y diagnostico sanitizado. Sin prompts de secretos enviados a agentes y sin elevacion silenciosa. F1 prepara base/automatizacion, F2 bootstrap de usuario y F7 valida paquete integral.

### 3.1 Base aprobada de privacidad y recuperacion D05/D06

Aprobacion expresa del titular del proyecto el 2026-11-24 como base F1 y objetivos de diseno, NO como homologacion legal, seguridad productiva o implementacion de F5/F7. Responsable operativo y de seguimiento: **LUIS ANGEL VALLEJO - DESARROLLADOR**. La zona oficial D01 es **America/Mexico_City**, exclusivamente entrada inicial de bootstrap segun RN-07, nunca override runtime de system_settings.

| Ambito                     | Politica aprobada y puerta de implementacion                                                                                                                                                                                                                                                                                                                                                                        |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Clasificacion/minimizacion | Usuarios/asignaciones/ejecucion/evaluaciones son informacion interna/personal restringida por rol Y alcance; evidencia/backups potencialmente sensibles. No datos reales en F1-F5 local. Sin datos extra ni contenido de archivos/tokens/DSN/passwords/cuerpos en logs.                                                                                                                                             |
| Evidencia privada          | Volumen u object storage privado fuera del directorio publico y de releases, claves generadas por servidor, minimo privilegio y descarga autenticada/autorizada. PDF/PNG/JPEG hasta 10 MiB, verificar extension/MIME/firma y SHA-256 sin considerar eso prueba antimalware. No enlaces publicos permanentes ni nombres/rutas elegidos por el cliente.                                                               |
| Cuarentena y escaneo       | Antes de habilitar cargas F5, probar antivirus mantenido: cuarentena privada no descargable/publicable ni valida para completar tarea hasta limpio confirmado. Error/timeout/indisponibilidad/desconocido: fail-closed, evidencia tecnica sanitizada y tratamiento por operador autorizado, sin fallback. Adaptador F5 implementado; configuracion/servicio reales pendientes, dobles sinteticos no los certifican. |
| Cifrado y custodia         | Para datos reales, cifrado en reposo de evidencia/backups y en transito cuando cruza host, claves separadas con rotacion y acceso auditado. Probar restauracion con sus claves. Los dumps tecnicos locales actuales tienen ACL privada, NO cifrado ni copia off-host; no trasladar a ellos datos reales ni afirmar cumplimiento productivo.                                                                         |
| Historia y retencion       | No purga automatica ni borrado/reescritura de originales, task_history, audit_events, solicitudes/releases terminales, fotos finales o evidencia. Antes de produccion, seguridad/legal/negocio fijan plazos por categoria, residencia, obligaciones y tratamiento de solicitudes de acceso/supresion; no inventar un plazo legal ni prometer CRUD destructivo. Mantener acceso restringido durante conservacion.    |
| Respaldos                  | Diarios y antes de cada release; retencion minima 30 dias, sin habilitar purgas en esta tarea. Conjunto consistente BD+evidencia y configuracion, manifest/hash, cifrado/copia fuera del dominio de fallo y claves por canal separado antes de datos reales. Fallo de respaldo o restore previo bloquea migracion conforme seccion 7. Programacion, copia off-host y alertas aun no implementadas.                  |
| Recuperacion               | RPO <=24 h y RTO <=4 h aprobados como objetivos de diseno, no SLA ni resultados de produccion. Restore aislado mensual y por release, con revision, integridad, historia, archivos y duracion documentadas. El ensayo local de 0.482 s de la seccion 7 del roadmap prueba solo recuperacion logica de dos tablas en el mismo cluster, no fallo de host, carga o RPO operacional.                                    |
| Continuidad                | Excepcion **sin suplente hasta 2026-12-24**, conservada por F5 solo local/sintetico; sustituto inicialmente propuesto coincidia con responsable. Sin responsable suspender migraciones/restores, no delegar credenciales informalmente. Designar/capacitar persona/cargo independiente antes de vencer o de datos reales/produccion.                                                                                |

Runbook/evidencias en [backend/README.md](../backend/README.md#evidencias-y-vistas-f5) y [F5](03-estado-actual-y-roadmap.md#11-kanban-timeline-y-evidencias-f5-local). No comandos historicos F1-F3 ni repetir apply F5 sobre origen0004. f5_local hizo ensayo restaurado previo/no-op origen y cuatro backups/restores, sin seeds ni archivos publicados, no release firmada. Fallo conserva mantenimiento/bitacora, sin reset. API/escritores deben detenerse por operador: herramienta rechaza sesiones ajenas y no las termina. Evidencia publicada futura exige backup/restore coherente BD+archivos adicional; dump F5 vacio de archivos no lo acredita. Almacen fuera del checkout, cuarentena y adaptador ClamAV fail-closed existen pero servicio/configuracion reales pendientes; sin muestras no confiables/datos reales bajo excepcion. F6/F7 exigen autorizacion nueva.

## 4. Instalacion A: PostgreSQL local

1. TI obtiene PostgreSQL 18 para SO/arquitectura homologados y verifica firma/checksum, permisos y licencia. Elegir portable como servicio de usuario dedicado o imagen fijada por digest con volumen persistente; no montar data en carpeta sincronizada. Usuario de servicio sin administrador; control de inicio/apagado y recuperacion documentado.
2. Solo si no existe cluster y destino esta confirmado vacio: inicializacion expresa con password fuerte por prompt y SCRAM. Nunca trust, password de ejemplo, borrar PID o reutilizar datos de otro major. Si existe cluster/base, detener el flujo de instalacion nueva y seguir inventario/actualizacion o recuperacion autorizada.
3. Configurar loopback/interfaz privada, HBA minimo y firewall. Si BD cruza host, TLS verify-full/CA; para mismo host restringido loopback se admite conexion local sin TLS solo con aprobacion de seguridad/ACL. No publicar 5432 al mundo ni en contenedor por defecto; volumen no equivale a backup.
4. Provisionar roles/base exacta mediante administracion autorizada, nunca con runtime. Verificar identidad, UTF8, conectividad por cada rol, btree_gist y restricciones. No usar init-dev del repositorio para instalacion productiva: es exclusivamente desarrollo con credencial publica.
5. Instalar paquete inmutable, configurar secretos y almacenamiento privado fuera del directorio de releases; validar permisos/espacio. Con todos los escritores detenidos, recorrer Alembic desde cero con el migrador y head del manifest. No create_all ni stamp. Base no vacia sin revision conocida: abortar para diagnostico, nunca marcar como nueva.
6. Crear esquema vacio mediante revisiones autorizadas. **F2 no ejecuta seeds** de usuarios/departamentos/workflow/catalogos/settings. Registrar intento/resultado externo y release_history; instalacion vacia marca backup no aplicable, nunca omite backup de datos previos. Futuras releases solo seeds expresamente aprobados conforme seccion 7.
7. F2 dispone de [CLI local](../backend/README.md#bootstrap-y-configuracion-f2), no ocote-admin cliente: init-auth con origen HTTPS explicito/claves privadas sin overwrite; bootstrap-admin por operador identificado con email/nombre y password getpass, Argon2id/auditoria, cero usuarios y lock exclusivo. Repetir no duplica/resetea; si ya hay usuarios, recuperacion aprobada. Custodia/entrega reales pendientes, no inventadas por herramienta. Luego admin configura nombre/zona/limites, prioridades/cinco horizontes y grafo atomico por API; configuration-status debe estar completo antes de uso posterior.
8. Verificar ready/revision/roles, configuracion, login/rotacion/logout y permisos con cuentas de prueba autorizadas; no dejar cuentas de demostracion. Probar evidencia si fase disponible, backup y restore aislado. Activar servicios/proxy y abrir solo con aprobacion; registrar version, duraciones, evidencia, responsable y entrega de runbook. Feature no implementada no se declara probada.

## 5. Instalacion B: PostgreSQL remoto gestionado

Cumplir preflight comun y pasos 5..8 de A; sustituir aprovisionamiento local por estas comprobaciones. No se distribuye ni administra data_directory, pg_ctl, HBA o binarios del servidor gestionado.

| Area         | Condicion obligatoria                                                                                                                                                                         |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Servicio     | PostgreSQL 18/minor homologada, region/residencia y mantenimiento acordados; probar permisos y btree_gist antes de comprometer proveedor                                                      |
| Red          | Endpoint privado/VPN o allowlist minima desde backend, DNS resoluble y firewall; sin acceso directo de SPA ni allowlist universal                                                             |
| TLS          | sslmode=verify-full, hostname del certificado y CA valida; archivo CA publicable no incluye clave privada; rotacion y expiracion probadas; no saltarse validacion                             |
| Roles        | Separar runtime/migrador/backup; permisos de extension aprobados con DBA del proveedor si no se concede CREATE EXTENSION; no exigir superusuario a runtime                                    |
| Conexiones   | Pool por proceso acotado y reserva operativa; suma de todos los workers/instancias bajo cuota; pool/statement/lock/connect timeouts, reciclaje y pre_ping validados                           |
| Migracion    | Endpoint directo separado de pooler transaccional; conexion persistente dedicada para lock de release; probar psycopg/prepared statements si runtime usa PgBouncer                            |
| Persistencia | Evidencias privadas con versionado/backup consistente y cifrado; no confiar en disco efimero de API                                                                                           |
| Recuperacion | Backups/PITR proveedor con retencion, permisos y restore aislado medidos; pg_dump portable por release y copia de evidencia fuera del dominio de fallo; verificar salida futura del proveedor |

Crear base con nombre exacto via interfaz/DBA permitido y verificar identidad/encoding/revision. Si proveedor impide nombre/extension/major requeridos, bloquear homologacion y registrar D06; no cambiar contrato silenciosamente. Timeouts por latencia no autorizan reintentos de mutaciones a ciegas: consultar version/resultado por request_id. Caida/failover/reconexion y vencimiento/rotacion CA se ensayan sin duplicar historia.

Nunca ejecutar init-dev ni fallback local contra nube. El helper solo entiende 127.0.0.1 y data_directory local; no es una herramienta remota configurable. No copiar holamundo a secretos del proveedor. Failover gestionado no reemplaza restore de una mala migracion ni garantiza consistencia con archivos externos.

## 6. API, exportaciones e integraciones

### Frontera MVP

API REST interna /api/v1 con OpenAPI versionado, esquemas/errores SDD y mismo origen HTTPS. Cada accion exige sesion vigente, rol y alcance, request_id y validacion; no es API publica anonima. UUID no autoriza. Cuentas humanas no sirven como cuentas de integracion ni se reutilizan refresh/access tokens en scripts de terceros. OpenAPI/Swagger en produccion queda restringido a responsables autenticados o no expuesto; health publico solo live sin detalles.

Exportacion interna sin job o tabla adicional en MVP: POST /exports/tasks y POST /exports/evaluations/{id} con format json/csv y filtros tipados. Admin/gerente global, lider solo departamento (evaluaciones finales), colaborador 403. Export de evaluacion solo final y siempre lee foto; export tareas usa proyeccion operativa autorizada sin binarios ni informacion administrativa. No existe export masivo de users/settings/audit/backups desde estas rutas.

- Servidor aplica alcance antes de filtros/joins/limite. Lectura consistente REPEATABLE READ con snapshot_at, zona y filtros efectivos; verifica identidad vigente antes de generar payload. Materializa resultado acotado antes de enviar headers, sin transaccion abierta durante descarga lenta. Sin datos: JSON items vacio/CSV cabecera; limite export_max_rows con lectura de limite+1: 413 EXPORT_TOO_LARGE, nunca truncar silenciosamente.
- Metadatos de JSON: schema_version, generated_at/snapshot_at UTC, organization_timezone, calculation_version cuando aplique, filtros, scope y row_count. CSV UTF-8 RFC 4180 con columnas estables y fechas ISO; contexto/corte/zona/version en columnas explicitas. No depende del separador regional de Excel.
- CSV usa serializador estandar: quoting correcto y neutralizacion formula-injection de cadenas que comiencen, incluso tras blancos/controles, por =, +, -, @ o tab/CR/LF; prefijar apostrofo antes de quoting, probar reimportacion segura sin ejecutar formulas. JSON conserva texto como dato escapado, nunca HTML activo.
- Content-Disposition attachment con nombre generado/saneado, MIME correcto, Cache-Control no-store y nosniff; sin enlaces publicos permanentes ni archivos temporales accesibles por proxy. Limites de frecuencia/tamano/tiempo probados con volumen. Cancelar descarga no altera tareas/fotos.
- audit_events registra export_requested y export_prepared o export_failed/denied con actor, filtro sanitizado, corte, filas y request_id; fallo de auditoria bloquea preparacion. No almacenar contenido exportado. Prepared significa respuesta preparada, no prueba de entrega/lectura; desconexion detectada se registra como fallo de transporte independiente sin fingir recepcion. Cliente usa descarga autenticada, no Bearer en URL.

### Fuera de MVP y condiciones para evolucionar

| Integracion                      | Motivo de exclusion                                       | Condiciones previas a autorizar                                                                      |
| -------------------------------- | --------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| ERP/contabilidad/inventarios     | Mapeos, PII y propiedad de datos no acordados             | Contrato versionado, responsables, alcance y reconciliacion                                          |
| Correo/mensajeria/notificaciones | Entrega, consentimiento y credenciales externos           | Proveedor aprobado, opt-in/politica, retries y observabilidad                                        |
| SSO/OIDC/SAML                    | Cambia identidad/provision/revocacion                     | Threat model, IdP, mapeo de roles y recuperacion local aprobados                                     |
| Webhooks/API terceros            | SSRF, firmas, reintentos y secretos nuevos                | Credenciales de servicio con scopes, rotacion, firma/replay, egress allowlist                        |
| IA externa                       | Transferencia/retencion de datos y metricas no gobernadas | Evaluacion legal/seguridad y autorizacion expresa, nunca ranking automatico                          |
| Importacion masiva               | Puede reescribir originales, duplicar o ampliar alcance   | Staging/preview, esquema/limites, validacion por fila, politica atomica, idempotency key y auditoria |

Futuro: definir autenticacion no humana separada, versionado/deprecacion, rate limits, errores trazables y revocacion; no asumir que JWT de una persona es diseno de integracion. Para mensajes externos, outbox transaccional con reintentos acotados/deduplicacion e idempotencia en consumidor; nunca llamada de red dentro del commit de negocio. Tablas/outbox/jobs/importadores se especifican solo al autorizar ese alcance, no se agregan a las 19 tablas MVP ni se declaran implementados.

## 7. Actualizacion controlada

Obligatoria en A y B para cada release con datos, incluso sin cambio de esquema. F1 prepara el ensayo local; automatizacion integral y homologacion cliente pendientes F7. La aplicacion nunca migra al arrancar; init-dev no participa. Operador autorizado conserva bitacora externa protegida, identidad, request_id y evidencia. release_history registra intentos; alembic_version solo revision. Si BD/tabla no existe, la bitacora externa preserva fallos y luego se incorpora sin falsear timestamps/resultados.

1. **Preflight y lock persistente.** Validar paquete firmado, instancia/cliente/base exactos, revision origen soportada, head unica exacta y compatibilidad de configuracion/PG. Guardar version anterior y nueva; espacio/cuotas para dump, restore y conversion. Un solo actualizador toma lock en conexion directa persistente durante TODO el protocolo, distinto al lock del helper o de cada transaccion. Si falla conexion/lock/revision, abortar sin mutar esquema.
2. **Mantenimiento sin escritores.** Aprobacion/aviso de ventana; proxy muestra mantenimiento, drenar y detener API, workers, schedulers y cualquier escritor externo. Confirmar cese de escrituras sin matar procesos indiscriminadamente. BD permanece disponible al operador/migrador. Registrar conteos/IDs/hashes de invariantes, revision y configuracion, incluido estado de archivos.
3. **Backup automatico previo y recuperabilidad.** Herramienta ejecuta pg_dump custom de base exacta con rol autorizado, codigo salida, tamano, SHA-256, manifest, cifrado/copia fuera del host; captura evidencias coherentemente sin escritores y configuracion/roles, claves por canal separado. pg_restore --list es solo inspeccion. Restaurar automaticamente a destino aislado autorizado con version/roles/extensiones compatibles, comprobar revision, FK/conteos/auditoria/fotos y archivos, duracion y checksum. Fallo/espacio insuficiente/no destino aislado: abortar SIN migrar. Snapshot/PITR gestionado complementa, no sustituye esta prueba por release. No usar --clean sobre cliente ni sobrescribir data. Aprobar retencion/coste de ensayo y limpieza del destino aislado antes de operarlo.
4. **Alembic forward.** Migrador y endpoint directo, artefacto inmutable: comprobar alembic current y alembic heads; ejecutar alembic upgrade head desde backend/ solo si head coincide con manifest. No DDL manual, create_all ni stamp para esconder divergencias. Cada revision publicada es inmutable; repetir upgrade ya aplicado debe ser no-op. Registrar pasos y revision real; un fallo detiene seeds/apertura.
5. **Configuracion conservadora, sin precargas de negocio.** F2 y evolucion empresarial mantienen catalogos/usuarios/plantillas/festivos/canales sin seeds ni demos. Operador configura explicitamente por UI; upgrade conserva valores/versiones/secretos/referencias existentes y registra solo cambios tecnicos aprobados por code/key mediante revision/backfill conservador. Conflictos de codigo/posicion/semantica detienen para resolucion, sin renumerar ni restaurar defaults. Nuevas claves requieren contrato tipado y faltantes quedan pendientes de captura; bootstrap admin solo instalacion nueva, nunca upgrade. La repeticion no duplica filas ni fabrica eventos.
6. **Integridad y smoke.** Revision igual destino y una head, todas las constraints/FK validas; comparar IDs/conteos esperados y task_history/audit_events/fotos finales/fechas originales contra invariantes. Nuevos eventos operativos se distinguen de hechos previos; no exigir hash total identico de tabla append-only que legitimamente crecio. Verificar evidencias, limites/settings, ready y permisos de las funciones entregadas. Fixtures sinteticos aislados o transacciones revertidas, sin alterar datos reales para simular una prueba.
7. **Reapertura aprobada.** Si todo pasa, activar componentes compatibles manteniendo proxy en mantenimiento hasta ready. Operacion aprueba, cambia proxy y permite escrituras gradualmente; monitoriza y registra fase/resultado terminal, duraciones, backup/restore y aprobacion por request_id. Fallo de registro antes de abrir bloquea apertura; si ocurre despues, bitacora externa registra el hecho y se reconcilia, no inventar rollback. Liberar lock al terminar controladamente. Sin DDL pendiente: upgrade no-op, pero backup/restore, integridad y smoke siguen obligatorios.

### Cambios de esquema con datos

- Revisiones Git exclusivamente en backend/alembic/versions; autogenerate es borrador a revisar. Una sola head por artefacto, revisiones origen compatibles enumeradas. No modificar revisiones ya publicadas ni apuntar a head de rama flotante.
- Expand/backfill/validate/contract: columna nullable/estructura paralela, backfill por lotes reanudables, comprobar conversion/ausencia de nulos, validar constraints y solo entonces NOT NULL/tipo final. Renombres con compatibilidad temporal; contract en release posterior con consumidores antiguos retirados y aprobacion. Nada de truncar o eliminar datos para hacer pasar constraint.
- Transacciones por revision cuando posible; no asumir que un error revierte revisiones ya confirmadas. CREATE INDEX CONCURRENTLY y pasos no transaccionales requieren plan/checkpoints/reanudacion probados. Registrar estado parcial sin stamp para ocultarlo.
- Preservar UUID/FK, fechas originales, task_history, audit_events, solicitudes terminales, release_history terminal y evaluation_items/fotos finales. Nuevas formulas usan calculation_version; no recalcular fotos historicas. Seeds nunca sustituyen backfill versionado o un cambio de negocio autorizado.

### Contingencia, no rollback universal

| Fallo                         | Accion autorizable                                                                                                                                                                                          |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Backup/preflight              | No migrar; conservar diagnostico, mantener o retirar mantenimiento solo con decision de operacion si version vigente sigue sana                                                                             |
| Revision transaccional falla  | Rollback de esa revision, inspeccionar current/estado real; anteriores pueden seguir aplicadas. Mantener mantenimiento y preferir fix-forward probado                                                       |
| DDL parcial/seeds/smoke falla | Conservar estado/logs/backup, seguir checkpoints probados; nuevo artefacto correctivo. Aplicacion anterior solo si esquema/datos siguen compatibles                                                         |
| Downgrade considerado         | Solo revision reversible ensayada, sin perdida/incompatibilidad y aprobacion expresa; nunca downgrade base automatico                                                                                       |
| Restore necesario             | Recuperar en base/cluster NUEVO aislado, validar BD/evidencia/roles y reconciliar bitacora de intentos; switchover aprobado, preservar origen fallido, no sobrescribir data ni restaurar --clean en cliente |
| Nuevas escrituras tras abrir  | Volver a mantenimiento, capturar estado y reconciliar/replay con responsables y RPO aprobado; backup previo puede perder cambios, no prometer rollback sin perdida                                          |
| Corte del actualizador        | Bitacora durable + release_history detectan intento running incompleto; nuevo operador verifica lock/procesos/estado, crea intento ligado por retry_of_id, no marca exito por version de binario            |

## 8. Aceptacion y entrega operativa

F1 demuestra base tecnica/revision, backup bloqueante y restore aislado; F2 parametros/usuarios/catalogos y bootstrap; F3 solicitudes/fechas; F6 exports; F7 paquete/instalacion/actualizacion completos en ambas modalidades. Una prueba local no homologa nube ni otra arquitectura.

Checklist de liberacion: firma/SBOM/licencias y vulnerabilidades; soporte D07; instalacion limpia; upgrade desde cada origen admitido y segundo upgrade no-op; seeds repetidos conservan configuracion; fallo de backup, revision, seed, red/CA y corte de proceso mantienen integridad; recuperacion aislada y switchover; RBAC negativo por ruta/API/export/evidencia; historial/fotos inmutables; TLS/pools/espacio/alertas; cuentas/secretos sin defaults; RPO/RTO medidos y responsables capacitados. Guardar evidencia fuera de Git si contiene datos privados.

Acta incluye: cliente/instancia/modalidad, version/commit/hash/revision, inventario de datos persistentes y secretos bajo custodia, responsables/soporte, resultados y limites, duraciones, ubicacion protegida de backups y aprobaciones. No cerrar con "instalado" por arrancar PostgreSQL ni con "migracion probada" por validar Markdown. La evidencia F1 es solo ensayo tecnico local, no ejecucion completa de estos procedimientos cliente.

## 9. Entrega empresarial sin archivos operativos

Contrato futuro D09..D16/RF-16..35; no instalador disponible ni autorizacion de ejecutar. Esta seccion concreta experiencia cliente y seccion7 sigue siendo el unico protocolo de release/contingencia, no se crea un segundo actualizador. [SDD/formularios](01-spec-driven-development.md#8-evolucion-empresarial-propuesta), [modelo](02-arquitectura.md#8-arquitectura-empresarial-proyectada), [portabilidad](04-entorno-y-portabilidad.md#9-portabilidad-empresarial-proyectada) y [F7..F12](03-estado-actual-y-roadmap.md#18-evolucion-empresarial-documental) son contratos coordinados.

### Frontera de configuracion

Secciones3..5 conservan requisitos de plataforma y antecedentes CLI F2, no obligan a que el cliente futuro edite .env/archivos/SQL. En F7 el instalador/supervisor sustituye esos pasos manuales por formularios y operaciones acotadas, preservando validaciones y permisos. Todo lo funcional/visual/seguridad/limites/modulos/almacenamiento/antivirus/correo/mensajeria/SSO/integraciones se guarda en PostgreSQL una vez accesible. Unicamente conexion PG/CA inicial/credenciales por identidad y raiz o referencia MASTER_ENCRYPTION_KEY quedan selladas fuera de BD; sin ese minimo no se puede descifrar ni alcanzar la fuente de configuracion. No prometer guardar la llave que abre la BD exclusivamente dentro de ella.

Instalador genera raiz256bits de forma segura por equipo/instancia y la protege en almacen SO; API no recibe clave migrador ni password administrativa PG. Registro sellado no es .env para editar. Claves JWT/TLS/SMTP/S3/IdP/tokens reversibles se guardan en boveda cifrada; hashes de password/API keys/feeds no se convierten en texto reversible. Material de recuperacion de raiz/certificados por canal independiente, custodia y suplente aprobados antes de operar. Backup de BD sin claves disponibles no acredita recuperacion.

### First-Run Setup Wizard

Estados persistentes: unpaired -> paired -> connection_verified -> schema_ready -> admin_created -> configured -> sealed. Antes de BD, instalador guarda checkpoint durable sellado; despues enlaza deployment_instances/job_runs/release_history con request_id sin borrar evidencia previa. Cualquier fallo queda failed/maintenance con paso recuperable aprobado; no volver a unpaired automaticamente. Estado es control tecnico del instalador, no fila de negocio precargada.

| Paso de UI futura             | Campos/accion                                                                                                                                        | Validacion, evidencia y salida                                                                                                                                                                                                                                                                                                           |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Emparejar equipo           | Instalador firmado abre canal HTTPS local y entrega capacidad de un uso al operador presencial; expira<=15min, ligada a instancia/navegador/CSRF     | No secreto en query/log/telemetria. Por defecto solo loopback; uso remoto requiere tunel autenticado/aprobado, no publicar wizard. GET /setup/status tambien exige capacidad o admin vigente; no enumera roles/DSN                                                                                                                       |
| 2. Elegir PostgreSQL          | Local portable incluido o externo/gestionado; host/port/database, usuarios/passwords separados, SSL/CA y confirmacion de identidad segun SDD         | Local aprovisiona binarios/cluster solo nuevos confirmados, nunca cluster del desarrollador. Externo exige roles/base preparados por DBA y red aprobada; no captura superusuario remoto ni cambia nombre ocoteAppDatabase silenciosamente                                                                                                |
| 3. Probar conexion y permisos | POST /setup/connection-tests, ambos DSN, config_hash/version y origen de prueba                                                                      | Probar identidad PG18/UTF8/nombre/SSL/CA/hostname/revision/extension/grants, timeouts y permisos negativos runtime; devolver resultados sanitizados por rol. verify-full obligatorio remoto; require/verify-ca solo diagnostico, nunca downgrade automatico. Prueba expira10min y ante cualquier cambio de campo                         |
| 4. Sellar y preparar release  | Confirmar destino/instalacion nueva o upgrade; registrar manifest firmado/custodia y generar/sellar raiz si es primera instalacion                   | No regenerar si ya existe raiz. Base no vacia/sin head conocida bloquea instalacion nueva; origen0005 sigue upgrade seccion7, no initdb ni stamp. btree_gist lo instala revision autorizada con permiso de DBA limitado, no concesion general automatica                                                                                 |
| 5. Migrar controladamente     | POST /setup/install devuelve202/job id, frontend consulta estado autenticado sin mantener password en formulario                                     | Agente separado usa migrador/endpoint directo/lock persistente, sin escritores. Base virgen confirmada puede registrar backup no aplicable; cualquier dato previo exige backup+restore aislado bloqueantes. Revision desde manifest y upgrade/no-op, grants/integridad/ledger; fallo mantiene maintenance, runtime nunca ejecuta Alembic |
| 6. Primer admin               | Email/nombre/password+confirmacion, nombre organizacion y zona IANA propuesta America/Mexico_City confirmada, origen HTTPS institucional             | Capacidad temporal y lock usuarios=0, Argon2id y audit; exactamente un admin elegido, sin identidad/password por defecto. Con usuarios existentes no crear ni resetear; usar recuperacion formal. No copiar password de conexion como password admin                                                                                     |
| 7. Configurar y aceptar       | Autenticar admin, completar parametros/catalogos/workflow vacios y configuracion tecnica local/ClamAV disponible; probar, guardar/activar versionada | Sin catalogos/departamentos/plantillas/defaults demo; complete=false bloquea operacion dependiente. F7 migra a BD configuracion de capacidades F1-F6 existentes; F8+ solo ofrece provedores/modulos instalados por fase. Prueba no activa ni certifica seguridad productiva                                                              |
| 8. Sellar cierre              | POST /setup/complete, confirmar custodia, backup/restore/smoke y runbook de instancia                                                                | Guardar setup_state=sealed, revocar capacidades, retirar rutas mutantes de setup (403/410 segun contrato), recibo SO sellado impide reabrir por borrar usuarios/tabla. Recuperacion solo flujo local supervisado/reautenticado, nunca endpoint de reset publico                                                                          |

La capacidad setup no es access token de negocio ni se persiste en storage SPA; vive en memoria temporal, se borra al cerrar y se renueva solo por emparejamiento local. API de setup no entrega DSN/password/clave ni screenshots de credenciales. Tramo inicial sin auditoria BD deja bitacora externa protegida y reconciliacion posterior con timestamps/request_id reales; fallo no desaparece por reintentar.

### Operacion diaria y cambios sensibles

Admin opera centro de configuracion e integraciones de SDD: secretos write-only, boton Reemplazar, indicador configurado/ultima rotacion; guardar/activar/desactivar con reason/expected_version y prueba ligada a version. No enlaces publicos a evidencia/logo/backups ni red de prueba para G/L/C. Revision atomica se recarga automaticamente en API/workers/proxy mediante supervisor; los procesos comparan revision y fallan cerrados ante incoherencia. Un cambio que requiere drenar TLS/pools se aplica como job supervisado, no solicita reinicio manual del servidor al cliente.

Cambiar conexion PG/ca/credenciales minimas usa formulario local de mantenimiento, prueba ambos roles, conserva bootstrap anterior sellado para contingencia compatible, y cambia unicamente tras backup/restore/confirmacion. Nunca redirigir una instancia con escrituras a una base aparentemente vacia; validar instance_id/head/invariantes. MASTER_ENCRYPTION_KEY no es campo del panel: rotacion por asistente de custodia genera epoch nuevo, verifica nuevas versiones y conserva claves antiguas necesarias para backups; no se imprime ni exporta por web. Cambios de IdP o autenticacion requieren ultimo admin local probado; mantener cookies/CSRF/Web Locks, no usar emergencia como bypass sin auditoria.

### Actualizacion incremental con configuracion cifrada

Se ejecutan exactamente gates de seccion7. El manifest futuro agrega settings_schema_version, bootstrap_schema_version, vault_format_version, key_epochs compatibles, integration_adapter_versions y funcionalidades instaladas, ademas de head/commit/firma/SBOM/SO. Estas son propiedades del paquete, no secretos ni parametros que sobreescriban la BD. Una revision no soportada o raiz no accesible bloquea antes de DDL. No editar0001..0005 ni tools/f1_local..f6_local/f6_visual para crear la proxima release: nuevo artefacto/herramienta bajo autorizacion propia.

| Elemento a preservar                       | Requisito incremental y prueba futura                                                                                                                                                                                                                         |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Valores/flags/politicas/branding/catalogos | Snapshot semantico antes/despues, IDs/versiones/ambitos conservados. Registry nuevo no rellena defaults; claves nuevas requeridas se presentan pendientes y operaciones dependientes permanecen cerradas hasta captura                                        |
| Secretos cifrados y bootstrap              | Copia consistente de ciphertext/key_refs/epoch y bootstrap sellado recuperable por canal separado; no descifrado en dump plano ni log. Cambiar formato con expand/dual-read temporal autorizado/validate, nunca doble autoridad indefinida ni fallback a .env |
| Claves/JWT/sesiones                        | Rotacion explicita/ventana compatible con kid y revocacion; no regenerar secretos al arrancar/actualizar, no ampliar expiracion de familias existentes                                                                                                        |
| Objetos/evidencia/fotos                    | Manifest/hash y backend/version de storage preservados; lectura de objetos antiguos verificada y no mover a proveedor activo sin migracion de objetos aprobada; evaluaciones/items originales se leen con su calculation_version                              |
| Colas/schedules/entregas                   | Pausar/reanudar con fencing/leases e idempotencia; sandbox de restore inhibe egress antes de arrancar. No reemitir evento ya terminal ni generar ocurrencia duplicada tras cambiar binario                                                                    |
| Historia/releases                          | Nuevos eventos operativos distinguibles, append-only y terminales intactos; comparar invariantes, reconciliar bitacora externa sin alterar resultados historicos                                                                                              |

Fallos siguen contingencias de seccion7: maintenance, evidencia, fix-forward preferido; downgrade solo ensayado/autorizado. Restore siempre aislado, requiere BD+objetos+raiz/epochs/ACL/roles y deshabilita egress/schedulers antes del smoke; switchover requiere aprobacion propia y unico escritor. No garantizar recuperacion por pg_restore --list, checksum o Markdown valido.

### Entrega al cliente y limites

Acta F7 incluye plataforma/proveedor efectivamente ensayados, clave publica de firma por canal independiente, inventario de configuracion BD sin secretos, custodios/suplente, runbook de emergencia, evidencias de wizard/TLS/roles/upgrade0005/no-op/backup/restore con archivos+claves y operacion de UI. F8..F12 agregan solo capacidades autorizadas y probadas de roadmap18; no se declara soporte universal S3/IdP/chat por un selector.

La consola RF-35 usa job_runs/backup_records/retention_policies, muestra salud/latencia/ultimo respaldo/estado release sin rutas/claves. Agente local admite backup/update/restore-verify sobre destinos aprobados, no SQL/shell/ruta libre. En gestionado, API proveedor/PITR requieren adaptador y permisos homologados, no root remoto. Retencion no purga originales/historia/fotos/evidencia; copia off-host/cifrado/restores medidos y responsables antes de produccion. Las excepciones locales vencen2026-12-24 sin renovacion automatica y no autorizan datos reales, integraciones o red compartida.
