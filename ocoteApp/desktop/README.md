# OCOTE Escritorio Para Windows

## Preparacion rc27 (2026-12-07)

[Acta50: P0/P1/P2 y gates](../docs/03-estado-actual-y-roadmap.md#50-oleadas-p0-p1-p2-para-rc27-2026-12-07)
y [contrato22](../docs/05-paquetizacion-instalacion-y-actualizaciones.md#22-oleadas-de-endurecimiento-rc27-2026-12-07).
Fuentes listas para revision; no EXE construido/instalado en esta pasada.

Reanudacion oficial de reopen usa recibo HMAC/config/artefacto originales y operador,
sin passwords SQL; rechazo conserva mantenimiento. Instalador atiende pending antes
de copiar, espera IPC y no fuerza runtime/PG para liberar binarios. Obsoletos solo del
inventario verificado, presupuesto real de disco y promociones con reintento acotado.
Job exclusivo de Chrome/Edge UUID; nunca host/PG/pg_ctl/migraciones/backups SQL.

PerfilPG Desktop explicito y durable, pool2/overflow0/recycle1800s/concurrencia8;
Web independiente. Caches CHECKED_HASH backend source-bound en payload, no ZIPWeb.
Rotacion solo launcher.log/desktop-upgrade.log; perfiles UUID solo tras procesos0,
sin borrar perfiles antiguos no acreditados ni datos personales del navegador.
Upgrade tiene limite cooperativo entre etapas seguras, no kill al vencer durante SQL.

Backend por lotes, reportes con spool privado/transporte64KiB,Angular39/39OnPush y
Kanban virtual/Timeline lazy. Gates647/47 omitidas,Angular286,produccion453.40kB/59,
Ruff/pip aprobados. No pruebaPG real/PC recien encendida ni garantia40-80MB de RAM.

Tras revisar/commitear en feature/desktop-app con checkout limpio y version nueva:

```bash
bash packaging/build-desktop.sh v1.2.0-rc27
```

No reutilizar rc26/renombrar EXE ni generar claves. Tareas OCOTE rc27 permiten repetir
backend offline, Ruff/dependencias, build production y visual sintetico. La instalacion
real requiere revision posterior; no se toco el perfil del operador durante estos gates.

## Reopen rc25 (2026-12-06)

Se corrige la ruta de cache del runtime temporal: depende del config, no del log.
Fallo primario y fallo de cierre quedan separados en diagnosticos seguros. Regresion
con proceso CLI/DPAPI/firma/TLS/HMAC reales y SQL simulado:250 pruebas/2 omitidas,
Ruff aprobado. No nuevo EXE ni modificacion de la instalacion actual.

Si un intento rc25 ya tiene complete.json pero conserva mantenimiento/pending, no
instalar rc26 primero ni borrar marcas. [Estado y plan del intento observado](../docs/03-estado-actual-y-roadmap.md#49-reopen-rc25-y-recuperacion-pendiente-2026-12-06)
y [contrato de recuperacion](../docs/05-paquetizacion-instalacion-y-actualizaciones.md#21-reapertura-temporal-y-recuperacion-rc25-2026-12-06).
Primero debe completarse una reapertura autenticada del mismo artefacto rc25 con el
helper corregido externo y autorizacion propia; luego procede actualizar a rc26.
La ruta normal de actualizar no reanuda automaticamente ese pending. No Setup/reset,
regeneracion de secretos, fuerza de procesos o retirada manual de mantenimiento.

## Arranque Y Cancelacion (2026-12-06)

Fuentes corregidas tras diagnostico de arranque frio y ventana cerrada sin proceso
terminado; [mediciones y limites](../docs/03-estado-actual-y-roadmap.md#48-arranque-desktop-cancelable-y-recepcion-rapida-2026-12-06)
y [contrato de recepcion](../docs/05-paquetizacion-instalacion-y-actualizaciones.md#20-apertura-desktop-y-recepcion-local-2026-12-06).
No nuevo EXE ni modificacion de rc23; el icono instalado necesita otra entrega autorizada.

X en STARTING cancela inventario/esperas o solicita STOP al host propio, mantiene
ventana hasta cierre seguro y libera IPC/mutex al terminar. IPC exige ventana visible
confirmada por Tk; instancia sin ventana/no respuesta ofrece cierre seguro y soporte,
no se acepta STARTING como foco exitoso ni se fuerza postgres.exe/borran PID. Cierre
normal conserva HTTP -> pool -> pg_ctl fast propio. <2s se acredita antes del runtime,
no para un PG activo lento; cierre pendiente sigue visible y no finge salida sana.

Recepcion DPAPI privada en LOCALAPPDATA/OCOTE/desktop/verification evita hashing completo
en aperturas estables: metadata del arbol + Ed25519/manifiesto por apertura, con deep
obligatorio ante falta/corrupcion/cambio. No equivale a verificar otra vez todos los bytes
ni defiende ataques de la misma cuenta que restauren metadata/controle el verificador.
Primera recepcion sigue costando verificacion profunda; no se distribuye cache DPAPI
del desarrollador. Verificadores standalone/upgrade mantienen comprobaciones completas.

Log desde LAUNCHER_BOOT/ENTRY_VERIFIED/TK_READY hasta BOOTSTRAP_END/HOST_SPAWN, UTC/PID/
launcher_elapsed_ms y etapas del host. Ultimas muestras, sin PG: activate_bundle1.8-2.2s,
verify_release1.7-1.9s; imports app.main4.35s frente8.66s con mismo Python instalado.
No son tiempo completo de login ni benchmark de PC recien encendida. Pruebas
Desktop/packaging241/2 omitidas y F11/F12 completas223 aprobadas; GUI Chromium/PG real y
arranque tras reinicio siguen pendientes. Sin commit/keygen/build/instalacion/SQL.

## Ciclo Desktop Vigente (2026-12-04)

### Candidato Y Alcance Actual

**Entregable final rc23 construido y verificado.** Usar el instalador normal de
~/OCOTE-Releases/v1.2.0-rc23/desktop; no los EXE sinteticos de los ensayos. Ed25519/SHA256
y fuentes desktop confirmados independientemente. Huella del EXE:
0e7d28955e52644351ea0be6719f37c6bf2d33c399319b4e91b009cbf0b8ac5f.
Ciclo local completo y gates aprobados; referencias inferiores a pendiente/rc19/rc20/
rc21/rc22 son historicas. Sin commit ni instalacion sobre datos del operador. Documentos
finales posteriores al build se conservan separados de la evidencia firmada.

Resultado final de pruebas: PG01033 aprobadas/111 omitidas/13 advertencias, Ruff y
pip check aprobados, ciclo Inno completo aprobado y0 procesos propios en9 perfiles.
El candidato final es rc23; versiones inferiores descritas aqui son historicas.
Tras verificar el build rc23, abrir ~/OCOTE-Releases/v1.2.0-rc23/desktop/OCOTE-Setup.exe
y elegir Actualizar conservando mis datos y configuracion actual. El asistente solicita
operator/passwords runtime/migrador/administrador SQL en campos privados, no por chat.
La instalacion sobre el perfil del operador no se ejecuto en estos ensayos aislados.
Firma desprendida Ed25519 no es Authenticode ni aprobacion productiva; estado corrupto,
ACL ajena o una actualizacion SQL activa siguen bloqueados por seguridad.

Para compilar otra entrega despues de rc23, usar otra version no existente:

```bash
bash packaging/build-desktop.sh v1.2.0-rc24 --working-tree-pilot
```

El ciclo Inno completo ya aprobo:1 prueba/0 fallas/0 errores/0 omitidas en3918.27s,
con instalacion limpia, rc13->rc14->rc15, IPC/host sin launcher, restores cifrados,
preservacion/reapertura, reparacion, desinstalacion y reinstalacion conservando datos.
JUnit: OCOTE-Releases/desktop-lifecycle-mutex-final.xml. No se uso el perfil del operador.
Las protecciones focales de PGDATA ajeno y upgrade SQL activo tambien estan aprobadas.
rc22 fue rechazado por huella cambiante antes de compilar, no se recomienda ni se
sobrescribe. Candidato final nuevo rc23 en construccion; referencias rc19/rc20/rc21
inferiores son evidencia historica. No modificar fuentes/tareas mientras construye.

rc20 esta construido en ~/OCOTE-Releases/v1.2.0-rc20/desktop. Incluye la reserva Inno
por propiedad real, no por existencia del mutex: observadores y abandono no bloquean;
otro propietario activo si. Prueba Inno minima nativa y25 regresiones installer aprobadas.
rc19 fallo ese gate y no se recomienda sobre datos del operador. El JUnit del ciclo
definitivo sigue pendiente en OCOTE-Releases/desktop-lifecycle-mutex-final.xml; no afirmar
cierre completo ni instalar sobre datos reales por el solo EXE. Firma Ed25519 desprendida
no equivale a Authenticode o homologacion productiva. Este cierre documental posterior
no modifica el ZIP, EXE, proof o firma ya construidos.

| Archivo                                                                                | Cambio de esta pasada                                                                                                                             |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| [bootstrap.py](bootstrap.py)                                                           | OWNER RIGHTS solo con propietario igual al usuario actual; Everyone sigue rechazado.                                                              |
| [installer_maintenance.py](installer_maintenance.py)                                   | Cierre sin comparar ZIP nuevo con release viejo; Win32 con handles estables/PGDATA, carrera de salida, fases y errores seguros; sin hooks viejos. |
| [installer/ocote-desktop.iss](installer/ocote-desktop.iss)                             | Reserva real/liberacion del mutex, soporte temporal autocontenido, mensajes silenciosos suprimibles y raiz/AppId de ensayo aislados.              |
| [managed_update.py](managed_update.py)                                                 | Preservar codigo/etapa, evidencia de fallos y reintentos solo previos al origen; mantenimiento posterior intacto.                                 |
| [../backend/tools/delivery_desktop.py](../backend/tools/delivery_desktop.py)           | Administrador separado validado solo para restore UUID; no elevar migrador ni usar admin en runtime.                                              |
| [../backend/tools/delivery_upgrade.py](../backend/tools/delivery_upgrade.py)           | Codigos nativos de restore, equivalencia0012 con catalogo/predicados READ ONLY/ROLLBACK y transacciones Alembic correctas.                        |
| [../backend/tests/test_desktop_launcher.py](../backend/tests/test_desktop_launcher.py) | Regresiones, Python/pythonw y ACL reales, SQL portable/restore cifrado, ciclo Inno y reserva nativa.                                              |
| [../backend/tests/test_packaging.py](../backend/tests/test_packaging.py)               | Reemplazo sin hooks obsoletos y huella estable del build piloto.                                                                                  |
| [../backend/tests/test_file_validation.py](../backend/tests/test_file_validation.py)   | Doble de orquestacion actualizado al limite de comparacion0012, sin omitir pruebas nativas.                                                       |
| [../packaging/ocote_release_tools.py](../packaging/ocote_release_tools.py)             | --working-tree-pilot con huella estable/proof firmado; modo normal sigue exigiendo Git limpio.                                                    |

launcher.py y runtime_host.py se inspeccionaron y conservaron: el cierre usa sus contratos
existentes y el test usa runtime_environment como el launcher. Revisiones/scripts/logos/
locks y el perfil del operador no se modificaron; no commit, reinicializacion ni restore
del origen. AGENTS/acta47/contrato19/tareas y guias registran autoridad, evidencia y limites.

Para otra compilacion usar una version nueva, por ejemplo:

```bash
bash packaging/build-desktop.sh v1.2.0-rc21 --working-tree-pilot
```

Conservar ZIP/SIG/publica/EXE/proof anteriores. Tras gate de ciclo aprobado, verificar
firma/huella y abrir el instalador normal, elegir Actualizar conservando datos y completar
las passwords correctas en el dialogo privado. No usar Limpia para eludir errores ni
borrar mantenimiento, pendientes, PGDATA o config. Desinstalacion conserva datos y llaves.

[Acta47](../docs/03-estado-actual-y-roadmap.md#47-ciclo-desktop-y-actualizaciones-sucesivas-2026-12-04)
registra esta correccion. Cierre no compara ZIP nuevo con release antiguo ni invoca
hooks viejos. IPC fallido permite terminar solo Python propio identificado por
ejecutable/script y handle estable; PG usa pg_ctl fast, ultimo recurso immediate con
identidad revalidada/WAL conservado. Ese ultimo modo necesita recuperacion al reiniciar;
no matar postgres.exe por nombre ni borrar PID. OWNER RIGHTS exige propietario actual;
Everyone sigue rechazado. Informes indican etapa/causa sin secretos.

Conservar datos mantiene state/vault/instances/config/TLS. SQL exige preflight, respaldo
cifrado/restaurado y reapertura. Password incorrecta previa al origen permite reintentar;
pendiente desconocido/mantenimiento tras mutacion requiere recuperacion, no mover config.

Desde Git Bash, usar version no existente y no editar fuentes durante el build:

```bash
bash packaging/build-desktop.sh v1.2.0-rc20 --working-tree-pilot
```

rc19 ya esta construido en ~/OCOTE-Releases/v1.2.0-rc19/desktop con EXE/firma/huella/proof;
el comando anterior prepara una entrega nueva rc20, nunca sobrescribe rc19.
Modo normal sin el flag mantiene Git limpio. Otra entrega necesita otra version;
no sobrescribir un rc publicado. Tras verificar firma/huella, ejecutar OCOTE-Setup.exe,
elegir **Actualizar conservando mis datos y configuracion actual**, abrir OCOTE y
capturar operador/passwords runtime/migrador/administrador SQL en campos privados.
No usar Limpia para resolver upgrades ni compartir passwords por chat. Procesos ajenos
o identidades no verificables se conservan; no se garantiza ignorar bloqueos de seguridad.

Repetir PG0 y ensayo SQL sin tocar el perfil actual:

```bash
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=0 PYTHONPATH=backend \
  backend/.venv/Scripts/python.exe -m pytest -q backend/tests
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=0 OCOTE_RUN_DESKTOP_LIFECYCLE=1 PYTHONPATH=backend \
  backend/.venv/Scripts/python.exe -m pytest -q backend/tests/test_desktop_launcher.py \
  -k real_portable_install_preflight_restore_and_owned_stop
```

La tarea **OCOTE Desktop: ciclo Inno aislado** compila versiones sinteticas con otra
raiz/AppId, sin accesos/GUI y con SQL propio de prueba; necesita insumos offline/ISCC/build
Angular. Sus EXE no se usan sobre datos reales. PG0 1019/111 omitidas/13 advertencias y
ensayo portable nativo aprobados; Inno completo aun en curso. Perfil del operador intacto.

Actualizacion de gates: PG0 final1027/111 omitidas/13 advertencias y SQL completo de
backup cifrado/restore autenticado/no-op/preservacion aprobados. Restore usa administrador
solo en UUID aislada para conservar la propiedad de extensiones, sin elevar migrador.
Comparacion0012 verifica estructura/predicados y mantiene seguridad; Alembic administra
sus transacciones. rc16/rc17 anteriores no son el candidato corregido para el operador.

El candidato rc19 incluye la carrera Win32 corregida: proceso salido durante snapshot
no se toma por bloqueador vivo. PG0/Ruff/pip/Architect/build ISCC aprobados; ciclo Inno
final aun pendiente de JUnit, no instalar sobre datos reales por el solo build.

## Actualizacion rc12 Y Recuperacion Del Intento Antiguo (2026-12-04)

El rechazo del piloto fue autenticacion de `ocote_migrador` a las01:20:08.796 CST
(07:20:08.796 UTC). La version instalada crea evidencia antes de conectar al migrador:
por eso un directorio vacio no demuestra `DELIVERY_EXISTING_ATTEMPT`. El error generico
`RUNTIME_INVENTORY:UPGRADE_REQUIRED_FAILED` ocultaba la causa y dejaba el pendiente.
La revision en solo lectura verifico11217 archivos: cero faltantes, diferencias o extras,
y ancla SHA256 correcta.

La correccion del checkout mantiene `-I -B`/`PYTHONDONTWRITEBYTECODE`, distingue la etapa
de upgrade/reopen y genera `failure.json` sin stderr, passwords o secretos. Valida primero
runtime/migrador en READ ONLY; el administrador SQL separado crea unicamente una base
`ocote_f2_restore_<UUID>` vacia para el ensayo, cierra sus conexiones antes del upgrade y
la retira sin FORCE solo con cluster/OID/dueno/sesiones verificados. Local pide `postgres`
y su contrasena elegida durante el Wizard; no concede CREATEDB ni otros privilegios a los
roles runtime/migrador. Las credenciales viajan solo por stdin y memoria, nunca en recibos.

Solo las causas explicitas previas al origen permiten archivar el pendiente propio para
reintentar. No se modifica el protocolo compartido de delivery ni se retira mantenimiento
automaticamente ante fallos del respaldo aislado. Recibos ausentes, fallos desconocidos,
cleanup pendiente o reapertura fallida conservan el bloqueo. Configuracion/TLS se
revinculan solo con reapertura verificada.

### Recuperacion Puntual Del Perfil Existente

Estos pasos son para el operador; no se ejecutaron sobre el perfil durante el diagnostico.
No aplicar a otro intento, ni quitar mantenimiento para desbloquear una release parcial.

1. Cerrar OCOTE y el instalador, esperar cierre cooperativo completo y confirmar ausencia
   de host/runtime/PostgreSQL propios y listeners de la instancia. No forzar procesos,
   borrar PID ni ejecutar initdb. Hacer un respaldo completo en frio de
   `%LOCALAPPDATA%\OCOTE` en una carpeta privada fuera de ese arbol, conservando ACL y
   todos los datos/DPAPI/config/TLS. DPAPI requiere el mismo usuario y equipo; esta copia
   no certifica restauracion en otro host. Sin respaldo verificado, detenerse.
2. Bajo `%LOCALAPPDATA%\OCOTE\desktop-installation`, comprobar que
   `desktop-update.pending.json` sigue indicando version `1.2.0rc12`, configuracion
   `upgrade-config-8c94a6f2465d458695fde3439e5bc047.json` y evidencia
   `upgrade-6b55ba147296409bae0524bb72f260e2`. La evidencia debe seguir vacia, sin
   `complete.json` ni `reopen.json`; `state/maintenance.json`, `state/local-failure.json`
   y `state/postgres-data/postmaster.pid` deben seguir ausentes.
3. Confirmar `state/sealed.json`: instancia `3fe1c418-4933-444c-ba76-7dc62ad86a6d`,
   head `20261130_0012`; `desktop-binding.json` debe seguir en `1.2.0rc11`, artefacto
   `81a263188f61ea4b7a6f976907dc7ce96637e21bdcfca83b5c7691c6c113c692`. Si cualquier
   valor cambia o aparece mantenimiento/evidencia terminal, detenerse y revisar el nuevo
   intento. No leer/bootstrappear DPAPI ni modificar configuracion, sellado o datos.
4. Solo con esas comprobaciones y el rechazo temprano de migrador correlacionado,
   renombrar **unicamente** `desktop-update.pending.json` a
   `desktop-update.failed-6b55ba147296409bae0524bb72f260e2.json` en la misma carpeta.
   Si el destino existe, detenerse. Conservar el directorio vacio y upgrade-config para
   auditoria; no borrar ni mover state, TLS, datos PG, binding o configuracion.
5. Preparar una version nueva firmada mediante [el pipeline existente](../packaging/README.md),
   incorporando backend y desktop corregidos; no volver a publicar rc12 con otro hash.
   Instalarla eligiendo **Actualizar conservando datos**, nunca **Limpia desde cero**.
   Introducir operador, contrasenas runtime/migrador correctas y administrador SQL en
   los campos privados. No enviarlas por chat ni conceder privilegios al migrador.
   Si falla antes del origen por credenciales, consultar `failure.json` y corregirlas;
   si hay mantenimiento/cleanup pendiente, conservar todo y usar recuperacion aprobada.

Esta pasada no instalo un EXE, aplico SQL ni comparo filas del perfil. Los tests ejecutan
archivos/ACL y un subproceso Python reales en temporales; PostgreSQL/upgrade/reopen usan
dobles. No acreditan un piloto PostgreSQL real ni autorizan publicacion automaticamente.
Validacion final Python3.13.12: PG01003 aprobadas/109 omitidas/13 advertencias, incluidas22
regresiones nuevas de actualizacion; Ruff backend/desktop/packaging, pip check, diagnosticos
de editor, comprobacion documental enfocada y git diff --check aprobados. Sin commit,
build de EXE, instalacion ni cambios al perfil del operador.

**Auditoria de ciclo completo (2026-12-02).** [Acta43](../docs/03-estado-actual-y-roadmap.md#43-auditoria-integral-y-perfilado-de-ocote-desktop-2026-12-02): inventario scandir completo/cancelable, recepciones locales a la apertura con comprobacion de cambios, host independiente y entrega sin revalidaciones consecutivas; ACL privadas correctas no se reescriben. STARTING/RUNNING secundarios solo enfocan, CLOSING espera/reutiliza ventana, preflight no bloquea Tk y ready tardio no abre otra app. TCP nativo y TLS IPv4 preservan hostname localhost/CA/identidad. Comparacion real instrumentada con dos procesos135821 ->30981ms hasta ready, host31879 ->15364ms; no incluye pintura/browser ni constituye SLA.168 pruebas/Ruff/pip/diff/ISCC real aprobados; perfil preservado y HTTP libre, sin instalar EXE/commit. Payloads nuevos precompilan CHECKED_HASH con inventario derivado y cliente -B; evaluacion mediana imports8123 ->2397ms, no incluida en el tiempo del piloto sin caches. Ver [perfilador](../packaging/desktop_profile.py), autorizado solo con identidad/STOP cooperativo y resultados fuera del perfil; el icono instalado no incorpora el checkout automaticamente.

**Reapertura TLS Python313 (2026-12-02).** [Acta42](../docs/03-estado-actual-y-roadmap.md#42-reapertura-tls-python313-y-readiness-diagnosticable-2026-12-02): CA/servidor nuevos incluyen SKI/AKI y validan con handshake TLS estricto real. Compatibilidad autorizada solo para formato legado verificado del perfil TLS local estandar: mantiene CA/firma/vigencia/hostname/CERT_REQUIRED, sin rotacion ni cambio global/remoto/PG. Host registra etapas/tiempos y rechazo permanente concreto, no espera120s ocultando TLS/403/identidad.151 pruebas/Ruff/pip/ISCC temporal/diff aprobados; host corregido del piloto ready200/identidad correcta/cierre0/config-TLS-checkpoints intactos. No instalador ejecutado ni icono actualizado. Host medido52.44s y preflight diagnostico231.88s: la lentitud de inventario/imports sigue pendiente; no se omiten verificaciones para acelerar.

**Payload autocontenido rc7 (2026-12-02).** [Acta41](../docs/03-estado-actual-y-roadmap.md#41-payload-desktop-completo-y-compilacion-iscc-real-2026-12-02): el builder copia todos los modulos .py/.pyw de desktop y exige bootstrap/launcher/runtime_host/pyw/managed_update/installer_maintenance. El helper de PrepareToInstall se extrae con Python y ZIP del propio EXE a temporal; no se exige que rc5/rc6 lo tengan en app. Inno bloquea payload incompleto y el helper tambien queda instalado para desinstalar.132 tests/Ruff/diff aprobados, incluida compilacion ISCC7 real contra payload de prueba; EXE no ejecutado ni instalado. El rc7 anterior no contiene estos cambios: generar una version nueva antes del piloto.

## Instalador Unico Y Reapertura Repetida

[Acta40](../docs/03-estado-actual-y-roadmap.md#40-acl-de-datos-e-instalador-unico-desktop-2026-12-02) sustituye el esquema de instalaciones/iconos por version descrito mas abajo. AppId fijo, carpeta LOCALAPPDATA/Programs/OCOTE Desktop y acceso OCOTE unico. Padres y binarios usan herencia Windows normal: no se les exige DACL privada. Solo desktop, desktop-installation/state/tls/app y config/log privados se normalizan para el usuario actual antes de arrancar; no cambiar padres, propietario o datos ajenos.

El instalador pide cierre cooperativo, verifica procesos y detiene PG propio con pg_ctl fast/wait/t15; si no puede verificarlos o cerrar, cancela con codigo/proceso en informe seguro. Luego desinstala binarios legados y retira sus accesos. Elige Actualizar conservando datos (default) o Limpia desde cero: esta ultima respalda datos/config/desktop en desktop-clean-backup-UUID, no borra release-signing ni pretende que DPAPI sea portable. El respaldo necesita plan de recuperacion aprobado.

Al conservar, primera apertura verifica el paquete firmado y version previa durable y aplica upgrade/restore/reopen si cambio version; reparacion del mismo artefacto conserva rutas/datos. Sellado con residuos del mismo intento abre directamente login. Setup sin instalar se respalda antes de regenerar; PGDATA/checkpoint ajeno/mantenimiento bloquean. -B y variable de bytecode en toda la cadena; errores registrados como DESKTOP_UNAVAILABLE:STAGE:ERROR_CODE.

Validacion130 pruebas/Ruff/diff aprobados: base/log/binarios creados con herencia normal, ACL padre/binarios intactas, triple apertura con verificadores/DPAPI reales, mantenimiento y modos con dobles. No EXE instalado, PG real ni piloto Inno homologado; requiere entrega nueva y aprobacion posterior. Los apartados fechados anteriores conservan evidencia, no ordenes actuales para instalar versiones paralelas.

**Segunda apertura rc5 (2026-12-02).** [Acta39](../docs/03-estado-actual-y-roadmap.md#39-reapertura-sellada-y-diagnostico-de-arranque-2026-12-02): el fallo real era installing.json del mismo intento junto al sellado, no bytecode ni TLS/permisos. Se acepta ese residuo solo cuando coincide instancia/solicitud/head; se conserva, no se borra. Estado sellado abre /login; fallo/checkpoint ajeno/mantenimiento siguen bloqueados. Setup que solo tiene prepared/paired y log tecnico se respalda antes de crear otro codigo, sin tocar PGDATA ni certificados.

launcher.log agrega etapa de arranque (RUNTIME_INVENTORY, APP_MANIFEST, STATE_CLASSIFICATION, TLS_VERIFY o CONFIG_INVALID) sin texto crudo/secretos. Cadena completa con -B/PYTHONDONTWRITEBYTECODE.114 pruebas desktop/Ruff/diff aprobados; evaluacion corregida del rc5 real paso en readonly, sin cambiar su estado o codigo. El EXE instalado necesita nueva entrega para incorporar la correccion. Reapertura legacy solo de mismo bundle/manifiesto/arbol intactos, no bypass de firma, cambio de version o actualizacion sellada.

## Cambiar De Version Sin Perder Estado

Actualizacion gestionada implementada y validada con dobles: [acta38](../docs/03-estado-actual-y-roadmap.md#38-revinculacion-y-actualizacion-gestionada-de-desktop-2026-12-02). Cierra OCOTE y espera STOPPED antes de instalar/desinstalar; Inno bloquea procesos gestionados y el launcher espera que termine el instalador. Cada version tiene registro y accesos propios. No se elimina desktop-installation, config, TLS, datos PG ni evidencias.

Al abrir el acceso nuevo, verifica bundle/Python313/ZIP/ancla y version firmada. No modifica Remote ni rutas personalizadas externas. La ancla y version anterior quedan en signing-public.pem/desktop-binding.json del perfil privado: no dependen de la carpeta de binarios antigua. Downgrade, otra clave, rutas corruptas o mismo numero con distinto artefacto se rechazan.

- Si solo quedaron prepared/paired sin datos/checkpoints: respalda config e intento efimero, conserva certificados y ruta de estado, revincula binarios al release nuevo y abre /instalacion con otro codigo. No borrar state manualmente.
- Si esta sellada: Tk muestra Actualizacion de OCOTE, explica respaldo cifrado y pide operador y las dos passwords SQL en campos privados. Ejecuta backup/restore UUID/migracion-no-op/preservacion, inicia runtime en mantenimiento y verifica reopen. Config cambia solo con recibo correspondiente; despues abre el runtime normal. No hay bypass por head igual.
- Si hay installing/maintenance/local-failure/PGDATA sin sellado o fallo de identidad: bloqueo con codigo detallado y referencia de evidencia. Conservar todo para recuperacion aprobada, no recrear raiz/admin.

Si ya se desinstalaron binarios antiguos sin haber guardado una ancla durable, se requiere recuperar la publica autorizada; nunca confiar automaticamente en la nueva. Targets nuevos deben contener application_version firmado; los antiguos rc no se renombraran. Desinstaladores publicados antes de este cambio no pueden adquirir estos hooks retroactivamente: cerrar primero y usar los accesos versionados nuevos.119 pruebas del ambito aprobadas; Inno/WMI/GUI/upgrade real pendientes de piloto, sin EXE/commit en esta tarea.

**Cierre rapido y medido (2026-12-02).** [Acta37](../docs/03-estado-actual-y-roadmap.md#37-cierre-http-acotado-y-diagnostico-por-etapa-2026-12-02): HTTP/keep-alive Uvicorn2s, STOP inmediato y force_exit solo del servidor HTTP si aun espera; despues engine.dispose y PG propio verificado con pg_ctl fast/wait/t10. Sin kill ni borrar PID. launcher.log registra http_stop_ms/db_dispose_ms/pg_stop_ms y timeout_stage; host pendiente mas de30s sigue bloqueado para revision. Modal diferido500ms para no parpadear en cierres completos rapidos.96 pruebas desktop aprobadas, keep-alive simulado<3s/Ruff/diff aprobados; tiempos de cliente real y nuevo EXE no acreditados por esos tests.

**Correcciones del piloto rc3 (2026-12-01).** [Acta34](../docs/03-estado-actual-y-roadmap.md#34-correcciones-de-ciclo-de-vida-y-setup-del-piloto-desktop-2026-12-01):92 pruebas desktop/PG0881/109 omitidas/Ruff backend-desktop/Angular257 aprobadas, no piloto instalado repetido ni nuevo EXE. El puerto HTTP ocupado ahora bloquea siempre; no se reutiliza el servidor anterior. Ventanas Chromium se siguen por ejecutable/perfil privado de cada apertura, aunque salga el padre; cierre normal de ventana, STOP del host y pg_ctl fast/wait solo de PG propio verificado.

El codigo se muestra en una ventana Tk no modal, seleccionable y de solo lectura. Copiar codigo muestra Copiado; se indica vigencia15min/hora de expiracion. Generar nuevo codigo solicita renovacion al servidor activo por canal privado, solo antes de installing/sealed/local-failure/maintenance. Invalida codigo/sesion/prueba anteriores: volver a emparejar en /instalacion. No se renueva automaticamente, no se elimina state y no se crea otro Administrador. Setup permanece en /instalacion ante vencimiento y bloquea login/SSO hasta confirmar modo Runtime.

La instalacion rc3 existente no incorpora estos cambios automaticamente. Requiere un paquete nuevo con backend/SPA/desktop coherentes y posterior autorizacion de EXE/piloto. Conservar intentos cerrados/parciales y solicitar recuperacion aprobada, no mover state ni borrar PID para simular instalacion nueva.

**Runtime vigente3.13.12 x64.** [Acta33](../docs/03-estado-actual-y-roadmap.md#33-migracion-controlada-a-python31312-2026-12-01) registra la migracion y sustituye las referencias312 de evidencia historica.82 pruebas desktop aprobadas; sin EXE nuevo ni instalacion cliente. Los insumos externos313 viven en offline-inputs/python31312;312 yrc2 se conservan sin mezclarlos ni reutilizarlos como313.

Lanzador aditivo para el mismo paquete OCOTE web/in-house. No hay un segundo frontend ni backend: se sirve el Angular de produccion y se reutiliza `tools.delivery runtime` del ZIP firmado. El codigo de escritorio vive en esta carpeta y sus pruebas en [test_desktop_launcher.py](../backend/tests/test_desktop_launcher.py). El incremento UX puntos1 y2 agrega preparacion privada de evidencias en backend y prellenado administrativo en Angular; [contrato15](../docs/05-paquetizacion-instalacion-y-actualizaciones.md#15-evidencias-privadas-y-cierre-visible-2026-12-01).

## Alcance Y Requisitos

- Windows x64 y Microsoft Edge o Google Chrome instalados y registrados. El instalador nuevo requiere Python3.13.12/Tk/pythonw incluido y dependencias aprobadas: no requiere Python previo ni Internet en cliente.
- Para Local nuevo: bundle firmado y aprobado con PostgreSQL portable, estado inexistente y confirmacion humana en el Wizard. Una instalacion existente exige su estado sellado/identidad/TLS, nunca se reinicializa por caida ni se migra desde el icono. No usar el checkout de desarrollo ni su cluster.
- Para Servidor: direccion HTTPS aprobada; el shell incluido abre el navegador sin iniciar/parar backend/PostgreSQL locales. La confianza del certificado servidor sigue el procedimiento corporativo.
- No Electron, paquetes Node, librerias GUI externas ni cambios a los locks. Las dependencias se preinstalan en release desde wheels del lock con --no-index/--require-hashes; no se ejecuta pip ni se descargan componentes al abrir el icono en cliente.
- La ventana es Edge/Chrome en modo App, sin pestanas ni barra de direccion. No es un motor WebView2 embebido y conserva los controles de seguridad del navegador. La sesion usa perfil exclusivo de escritorio.
- La implementacion se valido solo con PG0: no se aplico0012, creo un administrador ni instalo un cliente real. El Wizard solo puede hacerlo en un destino nuevo tras entrada/aprobacion humanas; instalacion existente sigue el protocolo de actualizacion.

La ejecucion silenciosa evita consolas, no consentimiento. El instalador y la confianza CA se muestran al usuario; emparejamiento, primer Administrador y sellado conservan los pasos humanos del Wizard existente. [Contrato16](../docs/05-paquetizacion-instalacion-y-actualizaciones.md#16-instalador-desktop-autosuficiente-y-offline-2026-12-01) gobierna Punto3; Punto4 textos/IDs queda para otra pasada.

## Archivos

| Archivo                                                      | Responsabilidad                                                                                                           |
| ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------- |
| [ocote_desktop.pyw](ocote_desktop.pyw)                       | Entrada de doble clic con pythonw y dialogo nativo ante fallo inicial.                                                    |
| [bootstrap.py](bootstrap.py)                                 | Inventario/firma antes de site/aplicacion, version privada, TLS y confianza CurrentUser consentida, nueve rutas atomicas. |
| [launcher.py](launcher.py)                                   | Configuracion, splash Tk, puerto/salud, navegador App, mutex/IPC y cierre del host propio.                                |
| [runtime_host.py](runtime_host.py)                           | Verificacion Ed25519/arbol antes de importar el paquete, identidad sellada y cierre cooperativo de Uvicorn/PG propios.    |
| [assets/ocote.ico](assets/ocote.ico)                         | Icono derivado del logo oficial, sin modificar public/logos.                                                              |
| [installer/prepare_payload.py](installer/prepare_payload.py) | Build offline desde runtime aprobado/wheels del lock, licencias/SBOM e inventario; no ejecuta instalacion de cliente.     |
| [installer/build_icon.py](installer/build_icon.py)           | Deriva ICO usando Pillow ya presente en el entorno de build; el launcher no depende de Pillow.                            |
| [installer/ocote-desktop.iss](installer/ocote-desktop.iss)   | Plantilla Inno Setup con accesos OCOTE en Escritorio y Menu Inicio del usuario.                                           |

## Configuracion Del Usuario

Se guarda en `%LOCALAPPDATA%\OCOTE\desktop-config.json`. Los logs, metadatos de instancia y perfil del navegador van en `%LOCALAPPDATA%\OCOTE\desktop\`, con permisos restringidos a la identidad del usuario. No contiene contrasenas, tokens de sesion ni comandos libres.

El primer arranque genera las nueve rutas desde el layout instalado y escribe el archivo de forma atomica y privada; no exige completarlas manualmente. El acceso **Configurar OCOTE (avanzado)** permite cambiar Local/Servidor o rutas explicitas. Cerrar primero OCOTE para cambiar configuracion. Una segunda ejecucion enfoca la instancia actual o espera su cierre, sin iniciar otra API. Una configuracion previa se conserva; no se convierte automaticamente en una actualizacion de version.

### Servidor / Red

```json
{
  "mode": "remote",
  "url": "https://ocote.empresa.example",
  "browser": "auto",
  "startup_timeout": 120
}
```

El dominio es un ejemplo a reemplazar, no un servicio real. `browser` acepta `auto`, `edge` o `chrome`. Solo HTTPS sin credenciales, query o fragmento. El navegador valida el certificado con la confianza Windows aprobada. No se levanta ni detiene backend/PostgreSQL local, no se administra el servidor y no se introducen rutas de ejecutables para este modo.

### Local

Ejemplo avanzado para una instalacion existente; no es un paso requerido en la instalacion nueva:

```json
{
  "mode": "local",
  "url": "https://localhost:8443",
  "browser": "auto",
  "startup_timeout": 120,
  "local": {
    "release_directory": "C:\\OCOTE\\release-v1.2.0",
    "python_executable": "C:\\OCOTE\\runtime-env\\Scripts\\python.exe",
    "state_directory": "C:\\OCOTE\\state",
    "artifact": "C:\\OCOTE\\delivery\\ocote-v1.2.0.zip",
    "signature": "C:\\OCOTE\\delivery\\ocote-v1.2.0.zip.sig",
    "public_key": "C:\\OCOTE\\trust\\ocote-release-public.pem",
    "ca_file": "C:\\OCOTE\\tls\\ca.crt",
    "tls_certificate": "C:\\OCOTE\\tls\\localhost.crt",
    "tls_key": "C:\\OCOTE\\tls\\localhost.key"
  }
}
```

El origen debe coincidir exactamente con el sellado. `--port` del runtime se obtiene de esa URL:8443 en el ejemplo, **no5432**. El directorio privado, la identidad DPAPI y las credenciales SQL se conservan; el launcher no solicita ni guarda la password administrativa.

La CA del ejemplo debe validar la cadena HTTPS del runtime. El navegador tambien debe confiar en esa cadena; configurar ca_file no instala confianza. El bootstrap nuevo ofrece confianza solo ROOT/CurrentUser con consentimiento explicito; tambien existe el acceso **Confiar CA local de OCOTE**. No LocalMachine automatico, ignore-certificate-errors, excepcion TLS global, downgrade HTTP ni regeneracion silenciosa.

No situar el arbol de release dentro de un repositorio Git. Se comprueba la firma y el SHA del ZIP/manifest y de cada archivo extraido antes de importar codigo del paquete. La publica debe estar aprobada por canal independiente; cambiarla junto al ZIP no establece confianza. El launcher/installer tambien requiere procedencia aprobada: la firma del ZIP no firma magicamente los archivos de desktop o el EXE de Inno.

## Evidencias Privadas Por Instancia

El bootstrap del Punto3 prepara TLS y configuracion, pero no crea state: lo hace el Setup existente para asignar el UUID real. Solo entonces prepara evidencias; no se inventa una identidad distinta desde el instalador.

Setup nuevo prepara antes de sellar `%LOCALAPPDATA%\OCOTE\instances\<instancia>\evidence`, con `quarantine` y `objects`. Se usa Known Folder del usuario Windows que ejecuta backend, no la carpeta del navegador. Crear carpetas no guarda ni activa un proveedor y no acredita que el setup haya terminado.

En Salud y custodia, al configurar Local Storage sin ruta previa, se propone la ruta recibida en metadata administrativa `default_local_storage_root`. Una ruta explicita o guardada prevalece. **Guardar** prepara tambien esa ruta y sus subcarpetas; **Probar** y **Activar** siguen siendo pasos separados. Si hay evidencias registradas, cambiar la raiz conserva `EVIDENCE_STORAGE_MIGRATION_REQUIRED`: no mueve objetos ni crea el nuevo destino para eludirlo.

Los directorios nuevos reciben desde su creacion una DACL Win32 protegida exclusiva del usuario y se validan con `private_root`. La preparacion es idempotente y no borra archivos. Carpetas existentes se validan sin cambiar sus permisos; ACL insegura, enlaces, junctions o arbol Git bloquean la operacion. Un error no autoriza reparar ACL ajenas ni borrar evidencias. Consultar metadata por GET no crea carpetas.

## Arranque, Instancia Unica Y Cierre

1. El acceso **OCOTE** ejecuta pythonw.exe y la entrada .pyw, no cmd, Bash ni PowerShell.
2. Un mutex por perfil Windows y un canal loopback autenticado con secreto efimero evitan dos lanzadores. El secreto permanece en archivo privado y no es una credencial de la API.
3. En Local, un puerto abierto solo se reutiliza si live devuelve200/alive y el host confirma ready autenticado, instancia y manifest del paquete sellado. Otro servicio, TLS invalido o identidad diferente se rechazan sin detenerlo.
4. Si el puerto esta libre, se inicia el host con CREATE_NO_WINDOW, sin variables PG/PYTHON heredadas. Las utilidades nativas hijas tambien quedan ocultas solo en ese proceso de escritorio. Sellado espera live200/ready con identidad; nuevo espera el Setup propio listo y abre /instalacion. Parcial/mantenimiento bloquea antes de probar el puerto.
5. Se usa un perfil exclusivo del navegador, sin extensiones, primera ejecucion ni proceso de fondo solicitados por el launcher. La ventana muestra exactamente la interfaz Angular del paquete instalado. Los avisos TLS o de politica del navegador no se ocultan ni se eluden.
6. Al cerrar la ventana por X, reaparece el splash con progreso indeterminado y **Cerrando OCOTE y deteniendo servicios...**. Se solicita cierre al navegador propio y se envia STOP por stdin al host propio. Uvicorn usa should_exit para ejecutar su cierre normal. EOF del canal tambien solicita cierre si el padre desaparece.
7. El host registra PostgreSQL iniciado tanto desde ensure_started como desde PortablePostgres.prepare, incluso si falla despues del arranque. Solo con propiedad confirmada y PID/instante de inicio/directorio/puerto/ejecutable iguales ejecuta pg_ctl stop -m fast -w. Un cluster preexistente no se detiene; no se borra postmaster.pid ni se fuerza ningun proceso.
8. Si el cierre seguro excede el presupuesto, pasa a STOP_PENDING, informa y mantiene ventana/mutex para diagnostico y reintento explicito. No marca STOPPED hasta confirmar salida; no se garantiza cierre instantaneo ni se mata la base o el navegador para que desaparezca una ventana.

Los estados de toda la aplicacion son `STARTING`, `RUNNING`, `CLOSING`, `STOPPED` y `STOP_PENDING`. Una reapertura rapida consulta ese estado por IPC autenticado: solo enfoca si recibe RUNNING y, durante inicio/cierre, espera con progreso hasta12s nominales mas el intercambio acotado en curso. No inicia una segunda API. Si continua pendiente, muestra aviso; cancelar espera al hilo de adquisicion antes de liberar la coordinacion. Una respuesta ausente no se toma como RUNNING. Si navegador y runtime terminan en momentos distintos, el estado publicado sigue pendiente hasta completar ambos.

**Uso compartido:** un runtime que ya estaba funcionando se mantiene al cerrar desktop. Para un servidor compartido o con tareas ajenas, preferir Remote o un runtime Local arrancado por su supervisor aprobado. El runtime que desktop inicia se considera dedicado a esa sesion; no usarlo como servicio compartido persistente y esperar que permanezca despues de cerrar la ventana.

Un corte de energia, fallo del SO o terminacion forzada de procesos no permite prometer ausencia absoluta de archivos PID. Ante un PID residual, seguir el diagnostico/aprobacion del runbook, nunca borrar el archivo automaticamente. El cliente de escritorio no incorpora un mecanismo de recuperacion destructiva.

## Mismo Codigo Y Actualizaciones

La ventana no lee src ni ejecuta ng serve. Consume el frontend ya construido del mismo ZIP de tools.delivery package que el canal web. Una correccion futura se implementa una sola vez en backend/src, se valida y se construye/firma una nueva entrega para ambos canales.

Eso **no significa autoactualizar desde Git** ni migrar instalaciones existentes al abrir el icono. Solo un destino nuevo permite instalacion tras confirmacion humana en el Wizard. Actualizar con tools.delivery y la ventana aprobada de mantenimiento/backup/restore/reopen. Si cambia release, actualizar rutas bajo ese procedimiento conservando state/identidad/CA/llaves; una configuracion previa no se reescribe automaticamente. No reutilizar un paquete antiguo renombrado.

No se agrego PWA en esta implementacion: requeriria tocar la presentacion/configuracion web fuera de desktop. No se instalo service worker ni cache offline PWA. Instalacion sin red no significa PWA; la arquitectura y build web permanecen intactos.

## Preparar Y Compilar OCOTE-Setup.exe

Requiere host de release aprobado Windows x64/Python3.13.12 e Inno7 con Spanish.isl. El canal web permanece independiente. No ejecutar estos pasos sobre el cliente ni adoptar la instalacion Python del desarrollador como runtime redistribuible.

1. Construir/firmar un ZIP nuevo con backend de Puntos1/2, cadena0012 y PostgreSQL portable, usando los gates habituales. Un rc1 anterior sin Setup.prepare_evidence se rechaza; no renombrarlo. Mantener ZIP/SIG/publica aprobados fuera del repo, sin empaquetar el CMD en desktop.
2. Obtener CPython3.13.12 x64 portable completo con Tcl/Tk, limpio de site-packages ajenos (no venv ni embeddable sin Tk). Aprobar procedencia, parche exacto, redistribucion y licencias CPython/Tcl/Tk/dependencias nativas. Aportar inventario JSON `format=ocote-python313-tk-v1`, `python_version=3.13.12`, `files` por ruta con bytes/sha256 y `components` con name/version/license_files. Debe cubrir todos los archivos y textos legales reales; su SHA256 se aprueba por canal independiente, no se inventa aqui.
3. Preparar wheelhouse Windows/Python3.13 para todos los pins del requirements.lock firmado, con hashes exactos y licencias dentro de las wheels. Sin sdists, dependencias nuevas ni cambios de pins. El release host obtiene esos insumos por su procedimiento aprobado; la PC cliente no descarga nada.
4. Preparar salida nueva fuera de Git. Ejemplo esquematico, reemplazar rutas/huella por insumos aprobados:

```bash
backend/.venv/Scripts/python desktop/installer/prepare_payload.py \
  --artifact "C:/OCOTE-Releases/nueva/ocote.zip" \
  --signature "C:/OCOTE-Releases/nueva/ocote.zip.sig" \
  --public-key "C:/OCOTE-Trust/ocote-release-public.pem" \
  --python-runtime "C:/OCOTE-Inputs/python313-tk" \
  --runtime-inventory "C:/OCOTE-Inputs/python313-inventory.json" \
  --runtime-inventory-sha256 HUELLA_SHA256_APROBADA \
  --wheelhouse "C:/OCOTE-Inputs/wheels-win313" \
  --output "C:/OCOTE-Releases/nueva/offline-payload"
```

El builder verifica firma/ZIP antes de leer el lock del paquete o preparar el runtime; comprueba copia, wheels/pins/licencias y ejecuta sonda de CPython exacto/x64/Tcl/imports/pip check. Emite sbom.cdx.json CycloneDX1.6 con licencias completas y archivos del runtime, runtime-inventory.json y offline-manifest.json/ancla. No extrae la aplicacion ni ejecuta su Setup en release. Intento fallido conserva diagnostico y nunca se compila/reutiliza: usar otra salida.

5. Solo con salida verificada, compilar fuera del repo. Ejemplo Git Bash; ajustar el compilador real y version, sin instalar/ejecutar el EXE como parte de este paso:

```bash
ISCC='C:/ruta-aprobada/Inno Setup 7/ISCC.exe'
MSYS_NO_PATHCONV=1 "$ISCC" \
  /DDesktopVersion=VERSION_NUEVA \
  '/DOfflinePayload=C:/OCOTE-Releases/nueva/offline-payload' \
  '/OC:/OCOTE-Releases/nueva' \
  desktop/installer/ocote-desktop.iss
```

6. Aprobar procedencia/firma Authenticode del OCOTE-Setup.exe por el proceso de la empresa y pilotar en Windows limpio sin Python/Internet, con version previa inexistente, consentimientos y credenciales humanas. Comprobar TLS, instalar/desinstalar, cierre/reapertura, estado parcial, rutas y preservacion. La firma Ed25519 del ZIP no firma el EXE. No publicar/homologar sin esos gates y autorizacion de operacion; PG0 no los reemplaza.

La desinstalacion no declara seguro borrar state, evidencias, llaves o backups externos. No cambiar el runtime de una empresa activa mediante el instalador de escritorio como sustituto del actualizador controlado.

**Insumos locales pendientes:** se encontro Python3.12.0/Tk del desarrollador, no runtime portable aprobado, inventario/licencias/huella ni wheelhouse de release. Se necesita un ZIP nuevo firmado con Puntos1/2. Inno7 y Spanish.isl si estan disponibles. No se compilo un nuevo EXE ni se altero el rc1 previo; no se sustituye un insumo ausente por una venv o binarios ficticios. Punto4 textos/UUID permanece sin cambios generales.

## Primer Arranque Y Confianza

La entrada instalada ejecuta Python con `-I -S -B`: sin PYTHONPATH ni site inicial ni escritura de bytecode. El bootstrap/interprete/verificador provienen del instalador aprobado. Se compara el inventario de Python/desktop/delivery con el ancla incluida y se verifica Ed25519/ZIP antes de habilitar site o importar la aplicacion. Esa huella detecta corrupcion; no sustituye firma/procedencia independiente del EXE ni protege un interprete que un atacante del mismo usuario haya reemplazado.

Se extrae solo a `%LOCALAPPDATA%\OCOTE\versions\<hash-manifest>\release`; una version existente necesita recibo y arbol exacto. TLS vive en `OCOTE\desktop-installation\tls`, con CA y servidor distintos, SANlocalhost/loopback, validacion de vigencia/cadena/llave y DACL exclusiva desde la creacion. La llave CA no se guarda; expiracion o incongruencia requiere rotacion aprobada, no regeneracion automatica. Aceptar el dialogo instala solo ca.crt en ROOT/CurrentUser; rechazar no instala ni omite TLS y el navegador puede bloquear hasta confiar por un procedimiento aprobado.

Estado en `OCOTE\desktop-installation\state`: si no existe, el icono abre `/instalacion` en la misma ventana App. El codigo inicial de15min viaja solo por pipe privado y dialogo local para entrada humana; no se agrega a URL/log/configuracion ni se empareja automaticamente. El usuario captura passwords, primer Administrador, zona y confirmacion. El dispatch existente activa el runtime al sellar y Angular navega a `/login` sin abrir otra ventana. Estado sellado valida DPAPI/identidad; parcial, mantenimiento, fallo local o bootstrap interrumpido bloquean antes de iniciar servicios o recrear secretos. Cerrar un Wizard incompleto no autoriza reabrirlo como nuevo.

## Pruebas Y Limites

```bash
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=0 PYTHONPATH=backend \
  backend/.venv/Scripts/python -m pytest -q backend/tests/test_desktop_launcher.py
backend/.venv/Scripts/python -m ruff check --config backend/pyproject.toml desktop
```

Las pruebas usan paquetes/llaves sinteticos, sockets, procesos, ventanas y PostgreSQL simulados; no abren GUI, no levantan PG y no tocan datos del desarrollador. Cubren Local/Remote, HTTPS, puerto ocupado/reutilizado, firma/tampering, instancia secundaria, ocultacion de hijos y parada cooperativa/identidad de PG.

Resultado del incremento2026-11-30:25 pruebas desktop aprobadas; PG0 completo791 aprobadas/109 omitidas/13 advertencias, Angular239/239 y Architect production success/434.15kB iniciales. Ruff backend y desktop con configuracion del backend/pip check aprobados. La prueba completa del instalador y de la ventana en host cliente permanece pendiente; estos conteos no la sustituyen.

Resultado UX puntos1 y2 del2026-12-01: slices test_evidence/test_f7/test_installation/test_desktop_launcher con113 aprobadas/9 PG omitidas/4 advertencias de dependencias, incluidas43 desktop; Angular afectado11/11 ChromeHeadless, Ruff backend/desktop y pip check aprobados. Nuevas carpetas/DACL Win32 comprobadas en temporales; SQL, PG, IPC, ventanas y procesos con dobles. No PG1, origen, servicios de aplicacion, GUI real, CMD ni compilacion/ejecucion de instalador en este incremento. No se construyo ni publico un paquete nuevo.

Resultado Punto3 del2026-12-01: slices evidencia/F7/instalacion/entrega/desktop con208 aprobadas/9 omitidas/5 advertencias,74 desktop incluidas; Angular setup.spec y platform.page.spec20/20, Ruff backend/desktop y pip check aprobados.25 focales posteriores a sonda de parche exacto aprobadas. El build completo de test usa Python/wheels ficticios y pip/subprocesos simulados; RSA/Ed25519/TLS/DACL solo se ejercitan en temporales. Firma alterada, paths maliciosos, site previo bloqueado, insumos incompletos, integridad, nueve rutas, estados nuevo/sellado/parcial y dispatch del Wizard cubiertos. No CA instalada en ROOT real, GUI, servicios, SQL/origen/PG1 o EXE nuevo.

Inno no estaba disponible durante la implementacion inicial2026-11-30; ahora esta disponible, pero faltan los insumos offline aprobados. No se verifico una ventana real Edge/Chrome o instalacion cliente en esta fase. Los gates sinteticos no son homologacion del interprete redistribuible, TLS en navegador ni instalador.

## Errores Y Soporte

| Situacion                                           | Respuesta segura                                                                                                                      |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| Falta paquete/estado/Python del runtime             | Preparar la instalacion y seleccionar rutas correctas; no ejecutar setup automaticamente sobre datos existentes.                      |
| Puerto ocupado o identidad distinta                 | No se mata el listener. Elegir la instalacion/origen aprobado o usar Remote al servicio correcto.                                     |
| Error TLS                                           | Preparar CA/certificado valido y origen sellado coincidente; no saltar validacion ni alterar AUTH_ORIGIN.                             |
| Desktop ya abierto                                  | El segundo acceso solicita foco; no crea otra API. Si esta cerrando, esperar antes de reintentar.                                     |
| PID PostgreSQL cambio                               | Se rechaza stop; conservar datos/PID/log y pedir diagnostico aprobado.                                                                |
| Cierre pendiente                                    | No forzar ni borrar PID. Revisar launcher.log y el estado del runtime con soporte.                                                    |
| Estado parcial/mantenimiento/bootstrap interrumpido | Bloquea sin recrear carpetas/secretos. Conservar evidencia y seguir recuperacion aprobada, nunca borrar state para reabrir el Wizard. |
| No aparece ventana App                              | Comprobar Edge/Chrome y cerrar una ventana OCOTE anterior del mismo perfil; no reutilizar el perfil del navegador personal.           |

Los dialogos muestran codigo/circunstancia y ruta de log privado, nunca contrasenas o DSN. No compartir logs/perfiles completos sin el canal aprobado. El log de runtime es el desktop-runtime.log del estado sellado con la rotacion fija del lanzador de entrega.
