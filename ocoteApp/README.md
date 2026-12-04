# OCOTE

## Descargas E Instalacion

Guia vigente al2026-12-04. Las entregas se publican como **prereleases** en
[GitHub Releases de LAngelVp/OcoteApp](https://github.com/LAngelVp/OcoteApp/releases).
Publicacion completada:5 assets Desktop y6 Web subidos y verificados por SHA256 en
GitHub, sin claves privadas ni datos locales. Se uso la sesion de Git Credential Manager
mediante la API; gh no estaba instalado. Antes de verificar los paquetes, Git estaba
limpio en4cb7b84. Web rc24 ya existia y se valido sin regenerarlo; Desktop rc23 conserva
su proof firmado de build piloto sobre el commit basef3def17. Este README se actualiza
despues de esos builds; no modifica sus artefactos ni crea un commit automaticamente.
Escritorio y Servidor son canales distintos: rc23 Desktop y rc24 Web no son el mismo
artefacto ni deben renombrarse para aparentar otra version. Los antecedentes inferiores
conservan sus fechas; sus pendientes historicos no sustituyen esta guia.

### Que Descargar

| Canal | Release | Assets de la entrega |
| --- | --- | --- |
| Escritorio Windows x64 | [v1.2.0-rc23](https://github.com/LAngelVp/OcoteApp/releases/tag/v1.2.0-rc23) | `OCOTE-Setup.exe`, `OCOTE-Setup.exe.sig`, `OCOTE-Setup.exe.sha256`, `ocote-release-public.pem`, `build-proof.json` |
| Servidor / Web auto-hospedado | [v1.2.0-rc24](https://github.com/LAngelVp/OcoteApp/releases/tag/v1.2.0-rc24) | `ocote-v1.2.0-rc24.zip`, `ocote-v1.2.0-rc24.zip.sig`, `ocote-release-public.pem`, `ocote-web-instalar.cmd`, `ocote-cliente.cmd`, `SHA256SUMS.txt` |

Descargar todos los assets del canal elegido y conservarlos juntos en una carpeta por
version. El EXE contiene Python/Tk, dependencias, PostgreSQL portable y Angular construido:
el usuario Desktop no instala Python ni npm. El ZIP Web contiene la aplicacion construida,
migraciones, binarios portable e inventarios; el CMD prepara el entorno del servidor.
`ocote-cliente.cmd` es solo un wrapper de compatibilidad, no otro producto.

**No usar Source code (zip/tar.gz)** como instalador: GitHub genera esos archivos desde
el tag de Git; no son los assets firmados, no incluyen el EXE ni el runtime offline y
no sustituyen el Angular construido o el protocolo de actualizacion. En un build piloto
sin commit, el proof registra la huella del arbol de trabajo ademas del commit base;
el archivo Source code tampoco reproduce necesariamente ese payload.

### Verificar Antes De Ejecutar

Obtener la huella de la clave Ed25519 por un canal confiable independiente. Una publica
o un archivo de hashes descargados junto al paquete no establecen confianza por si solos.
Huella de la publica de estas entregas: `f680de34ebfd21957759ee7da5f8ef1b6ca996bebfb903d221e9d14963554a6a`.
SHA256 detecta cambios; Ed25519 autentica el payload firmado. La firma desprendida
del EXE no es Authenticode ni elimina las aprobaciones de TI/SmartScreen.

Desde Git Bash, en la carpeta descargada, comprobar primero los hashes:

```bash
# Escritorio
sha256sum -c OCOTE-Setup.exe.sha256
# Servidor / Web
sha256sum -c SHA256SUMS.txt
```

Para verificar Ed25519 en un equipo de TI con Python3.13.12 x64 y cryptography confiables,
ejecutar en la carpeta del canal. Sustituir la huella solo por la aprobada independientemente:

```bash
py -3.13 -I -B - <<'PY'
import base64, hashlib, json
from pathlib import Path
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
approved = "f680de34ebfd21957759ee7da5f8ef1b6ca996bebfb903d221e9d14963554a6a"
key = serialization.load_pem_public_key(Path("ocote-release-public.pem").read_bytes())
assert isinstance(key, Ed25519PublicKey)
raw = key.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
assert hashlib.sha256(raw).hexdigest() == approved, "Clave no autorizada"
desktop = Path("OCOTE-Setup.exe").is_file()
files = [Path("OCOTE-Setup.exe")] if desktop else list(Path(".").glob("ocote-*.zip"))
assert len(files) == 1, "Usar una sola entrega por carpeta"
artifact = files[0]
envelope = json.loads(artifact.with_name(artifact.name + ".sig").read_text())
payload = envelope["payload"]
encoded = json.dumps(payload, sort_keys=True, ensure_ascii=True).encode("ascii")
key.verify(base64.b64decode(envelope["signature"], validate=True), encoded)
assert payload["key_id"] == approved
field = "sha256" if desktop else "zip_sha256"
assert hashlib.sha256(artifact.read_bytes()).hexdigest() == payload[field]
if desktop:
	assert hashlib.sha256(Path("build-proof.json").read_bytes()).hexdigest() == payload["build_proof_sha256"]
print("Firma Ed25519 e integridad verificadas")
PY
```

No ejecutar si falla una comprobacion. No descargar el verificador o sus dependencias
desde el mismo ZIP todavia sin autenticar. En el clon confiable, las herramientas de
[packaging](packaging/README.md) tambien verifican manifiesto, inventarios y firmas.

### Escritorio: Nuevo Y Conservando Datos

Instalacion nueva: ejecutar el EXE verificado como el usuario Windows que usara OCOTE,
abrir el acceso OCOTE y completar el Wizard: Local/Servidor, emparejamiento, credenciales,
primer Administrador y zona. Confianza CA solo con consentimiento CurrentUser. No crear
otro Administrador ni inicializar un cluster encima de datos existentes.

Actualizar/reinstalar: ejecutar el EXE nuevo encima de la instalacion actual y elegir
**Actualizar conservando mis datos y configuracion actual**. El instalador cierra procesos
propios verificados; no termina procesos ajenos ni una actualizacion SQL activa. Abrir
OCOTE y completar el preflight privado de operador/runtime/migrador/administrador SQL.
Antes del origen exige backup cifrado, restore UUID aislado, preservacion/no-op y reapertura
TLS verificada; solo entonces revincula configuracion. Desinstalar conserva datos y llaves.

Se permiten versiones sucesivas, incluido rc13->rc14->rc15, con cada entrega firmada y
gate completo. Mismo artefacto permite reparar; downgrade, otra clave o mismo numero
con otro hash bloquean. No renombrar paquetes, mover config ni borrar mantenimiento para
sortear errores. Detalles y limites en [desktop/README.md](desktop/README.md).

### Servidor / Web: Nuevo Y Conservando Datos

El kit actual se valida para Windows x64, Python3.13.12 y PostgreSQL18; no promete soporte
Linux por contener un ZIP. TI prepara Python/cryptography confiables, HTTPS, red, roles
separados y la custodia de llaves. `OCOTE_WEB_HOME` selecciona el perfil privado; mantener
esa ruta, origen, CA y usuario Windows en actualizaciones. DPAPI no es portable por copiar
archivos a otra cuenta/equipo. Para offline, aportar wheelhouse aprobado.

En **cmd**, dentro de la carpeta verificada, solo para un destino nuevo:

```bat
ocote-web-instalar.cmd instalar
```

Completar el Wizard HTTPS que muestra el comando. Sobre una instalacion sellada nunca
repetir instalar. TI detiene API/workers con su supervisor, conserva datos/llaves y aplica
[el protocolo de actualizacion](docs/05-paquetizacion-instalacion-y-actualizaciones.md#7-actualizacion-controlada):
preflight, destino UUID de restore preparado/autorizado, backup cifrado autenticado,
ensayo/no-op, migracion/preservacion y reapertura. El kit no instala servicios ni homologa
automaticamente el agente de restore; validar esa preparacion antes de una operacion real.

```bat
ocote-web-instalar.cmd plantillas
ocote-web-instalar.cmd actualizar
ocote-web-instalar.cmd reabrir
```

Son etapas distintas, **no un bloque para ejecutar consecutivamente**: plantillas solo
genera configuracion de supervisor; actualizar exige escritores detenidos y restore
aislado; antes de reabrir se inicia el runtime nuevo en mantenimiento con las rutas
indicadas por la herramienta. Reapertura verifica recibo/instancia/HTTPS antes de quitar
mantenimiento. Fallo conserva estado/evidencia; no sobrescribir el cluster ni restaurar
el origen manualmente. Cada -rc* sucesiva necesita su gate y una version nueva.

**Limite del CMD Web actual:** `actualizar` genera un nombre UUID pero no aprovisiona
esa base de restore ni su administrador. No usarlo como actualizador autonomo contra
una instancia con datos. TI debe validar primero la preparacion/restauracion aislada y
sus permisos mediante el protocolo de la guia05; el CLI `tools.delivery upgrade` admite
un destino de restore explicito preparado, pero eso no acredita su seguridad por si solo.
Esta publicacion verifica el kit y sus firmas, no ejecuta ni homologa una actualizacion
SQL de servidor. Desktop usa su propio orquestador de restore administrativo aislado.

### Construir Y Publicar

Desde un checkout limpio con insumos/custodia aprobados, usar una version no existente:

```bash
bash packaging/build-web.sh v1.2.0-rc25
bash packaging/build-desktop.sh v1.2.0-rc25
```

Los comandos son operaciones separadas, sin commit/keygen/publicacion automatica. Solo
un piloto Desktop autorizado admite --working-tree-pilot, con huella estable y proof.
Subir exclusivamente los assets listados por canal. Nunca claves privadas, estado,
datos, logs, backups, wheelhouse o carpetas .build-work. Publicar un -rc* como prerelease
no homologa produccion ni renueva las excepciones de seguridad del proyecto.

## Antecedentes Tecnicos

**Runtime vigente Python3.13.12 x64 (2026-12-01).** [Acta33](docs/03-estado-actual-y-roadmap.md#33-migracion-controlada-a-python31312-2026-12-01) gobierna la migracion autorizada: .venv313,60 pins conservados/lock con hashes cp313, PG0863/109 omitidas/13 advertencias, Ruff/pip aprobados. Scripts e insumos externos313 separados de312; sin SQL/PG1/servicios/instaladores/EXE ni commits. Un ZIP nuevo firmado313 sigue pendiente; rc2 y evidencias312 son historicos, no reutilizables como313.

**Escritorio Windows aditivo implementado y validado con dobles (2026-11-30).** [Uso y plantilla Inno](desktop/README.md)/[acta29](docs/03-estado-actual-y-roadmap.md#29-escritorio-windows-aditivo-2026-11-30). desktop/ abre el mismo paquete firmado en Edge/Chrome modo App, con perfil aislado, splash/configuracion Tk, instancia unica y procesos propios ocultos. Remote solo abre HTTPS; Local reutiliza runtime ya sellado o inicia tools.delivery en host propio y solicita cierre cooperativo/API/PG solo si los inicio, sin borrar PID ni matar PostgreSQL. No frontend/backend duplicados, Electron, dependencias nuevas, PWA ni cambios a src/backend/app/migraciones/locks/tools.delivery. PG0 791/109 omitidas/13 advertencias,25 pruebas desktop, Angular239/Architect434.15kB/Ruff/pip aprobados. No GUI/PG real ni instalador EXE compilado: Inno no disponible; no homologacion por mocks. Configuracion local requiere paquete/estado/TLS preparados previamente.

**Validacion de archivos v1.2.0/0012 implementada y validada offline (2026-11-30), no aplicada.** [Contrato13](docs/05-paquetizacion-instalacion-y-actualizaciones.md#13-validacion-de-archivos-y-revision0012-2026-11-30)/[acta28](docs/03-estado-actual-y-roadmap.md#28-validacion-de-archivos-y-revision0012-2026-11-30). Administracion > Salud y custodia > Proveedores permite Windows Defender recomendado en Windows, ClamAV o Solo validacion estructural sin antivirus. Guardar/probar/activar; estructural requiere password actual, motivo y riesgo aceptado/auditado. No fallback ante fallo del antivirus elegido; metadata distingue antivirus de formato. Nueva0012 conserva0001-0011 y datos previos, artefacto soporta0011->0012/0012->0012 con respaldo cifrado/restore aislado/no-op y mantenimiento. PG0 766/109 omitidas, Angular239/Architect434.15kB/Ruff/pip aprobados; no PG1/SQL/origen ni motores reales homologados. Wrappers externos sin cambios automaticos; no publicar v1.2.0 como homologada por gates sinteticos.

**PostgreSQL portable Local integrado, validado con simulaciones (2026-11-27).** [Contrato y parametros](docs/05-paquetizacion-instalacion-y-actualizaciones.md#12-postgresql-portable-integrado-2026-11-27)/[acta27](docs/03-estado-actual-y-roadmap.md#27-postgresql-portable-local-integrado-2026-11-27). package --postgres-dir incorpora bin/lib/share sin cluster vivo, con SHA256/Ed25519 y cada archivo nativo en SBOM. El Wizard Local prepara cluster nuevo privado/roles/base fija ocoteAppDatabase/admin/sellado; Nube conserva su conexion externa verify-full/CA. Runtime inicia solo su cluster sellado antes de API/workers; nunca initdb al arrancar. PG0 744 aprobadas/108 omitidas, Angular233/233, Architect434.15kB, Ruff/pip aprobados. Sin PG1/SQL real/capturas/servicios ni lectura de database/data; ensayo real portable/host limpio y procedencia/licencias pendientes. Retiradas1583 rutas previas de PostgreSQL solo del indice por autorizacion expresa, archivos locales conservados y exclusion reactivada; sin commit.

**Etapa2 Release Engineering implementada/validada localmente (2026-11-27), sin despliegue.** [Reporte y piloto Etapa3](docs/03-estado-actual-y-roadmap.md#26-etapa2-release-engineering-2026-11-27)/[runbook](docs/05-paquetizacion-instalacion-y-actualizaciones.md#11-etapa2-release-engineering-2026-11-27). Firma Ed25519 separada y clave publica explicita obligatoria, SBOM CycloneDX1.6 determinista/1034 componentes, reapertura sin SQL con recibo autenticado/identidad/healthTLS y plantillas Windows no instaladas. PG0715/108 omitidas/Ruff/pip aprobados; paquete reproducible/SBOM/firma-verificacion con clave efimera externa, no identidad de firma cliente. Auditoria real npm0 criticas/0 altas/21 moderadas/0 bajas; Python60 pins,2 avisos unicos de setuptools80.9.0 (1 moderado/1 bajo), locks sin cambios y excepciones2026-12-24 no renovadas. Requiere decision de riesgo/remediacion aparte antes de promocion, no actualizar locks sin autorizacion. Sin PG1/SQL/capturas/reinicios/PowerShell; servicios ya sin listeners al inicio, no arrancados por esta etapa. F1-F12/F7 y sus evidencias permanecen cerrados/inmutables; no equivale a piloto cliente, firma real o homologacion operativa.

**Bloque final F7 cerrado local/sintetico (2026-11-27): Setup Wizard web y empaquetador/actualizador in-house.** [Acta de cierre vigente](docs/03-estado-actual-y-roadmap.md#cierre-local-del-bloque-final-f7-setup-y-distribucion-2026-11-27) sustituye los bloqueos historicos siguientes. Revision03/huella69653b18 sin cambios durante gates: limpieza exclusiva del residual aprobada, UUID1/1/sin omitidas/51.09s y PG1 completo802/802/sin fallos ni omisiones/1117.23s. Paquete extraido/setup0011/no-op/admin/DPAPI/sellado irreversible/bloqueo posterior/upgrade-backup cifrado-restore/preservacion acreditados realmente en UUID. Cero UUID/sellos/mantenimiento, origen sellado0011/72 tablas/12 releases/filas-seguridad-raiz intactos READ ONLY; PG15972/API18636/UI24780 sin reinicio/salud200/200/403 directa-proxy/TLS estricto/8445 cerrado. Nueve documentos actualizados;0001-0011/54 protegidos intactos. No repetir captura/gates/admin sin nueva autorizacion propia. Cierre tecnico local, no firma/entrega en host cliente ni homologacion de conectores/ClamAV/proveedores/custodia/off-host reales; paquete de ensayo sin firma y confianza del autofirmado del cliente integrado pendiente.

**F7 final: UUID empaquetado aprobado, PG1 interrumpido por timeout; no cierre (2026-11-27).** [Acta vigente/revision03](docs/03-estado-actual-y-roadmap.md#f7-final-uuid-aprobado-pg1-interrumpido-por-timeout-y-revision03-2026-11-27): revision02/7e53 ejecuto UUID1/1 sin omisiones/50.72s, pero el limite fijo1200s corto PG1 sin conservar su resultado final; todos los sellos revocados. Quedo una UUID temporal sin sesiones, no eliminada sin nueva captura; origen0011/72/12 y hashes completos/seguridad intactos, salud200/200/403 API-proxy/TLS estricto/PIDs conservados. Driver corregido localmente con logs privados directos/progreso, presupuesto dentro del TTL60min sin renovacion, Job Object de procesos propios y limpieza UUID acotada. PG0694/108 omitidas/Ruff/pip aprobados; nueva huella69653b18877a5aa7da30b7d9e23da658adaaa8d2c1d32029415cb30dc4752b7c/230 archivos/revision-03. Requiere nueva captura con manifiesto revision03, confirmando limpieza del residual exacto y reensayo; no usar revision02 ni declarar cierre/homologacion por UUID o PG0.

**F7 final/Corte2 bloqueado en upgrade de boveda; correcciones locales integrales listas (2026-11-27), no cierre.** [Estado vigente/evidencia/revision02](docs/03-estado-actual-y-roadmap.md#f7-final-corte2-bloqueado-en-boveda-y-correcciones-locales-2026-11-27) sustituye las esperas inferiores en lo actualizado. Ensayo UUID fallo1/23.53s tras instalacion0011/no-op/admin/sellado; columna version inexistente en encrypted_secrets, real secret_version/SQLSTATE42703, ocultada por contexto de conexion. Corregidos ambos problemas y reforzados restore desde cifrado autenticado/limpieza, ensayo con backend extraido del ZIP aprobado y contador JUnit que impide aprobar UUID omitido.40 focales/PG0686/108 omitidas/Ruff/pip aprobados, nueva huella7e53bbd889f84719192be5d9e220cb27b4c4dbd0ae8b1224bcbc29a3babf119a/230 archivos/revision-02. PG1 no iniciado/sellos revocados/UUID0/origen0011-72-12 y hashes completos/seguridad preservados READ ONLY, sin reinicio8000-8443. Nueva captura visible ligada al manifiesto revision-02 y confirmacion de huella antes de repetir UUID/PG1; no reutilizar eb97/revision-01 ni declarar homologacion por gates locales.

**Bloque final F7 autorizado: Setup Wizard web y distribucion in-house, Corte1 tecnico validado localmente.** [Acta25/limites/evidencia](docs/03-estado-actual-y-roadmap.md#25-bloque-final-f7-corte1-2026-11-26). Asistente separado para destinos nuevos, emparejamiento de un uso/DPAPI/roles separados/TLS verify-full/sellado irreversible; runtime normal siempre deniega setup. Empaquetador SHA256 reproducible y actualizador0011->0011 con backup cifrado/restore UUID bloqueante/preservacion, sin reutilizar helpers de apply. PG0679/108 omitidas/Ruff/pip, Angular230/Architect434.15kB, visual18 capturas1280-360/143 muestras de contraste activo aprobados. Huellaeb97bb06 de230 archivos; manifiesto/ZIP de ensayo en evidencia privada. No PostgreSQL/PG1/UUID/captura/reinicio8000-8443/PowerShell en Corte1;54 protegidos intactos/API18636/UI24780/cero sellos y mantenimiento/8445 cerrado. **ocoteAppDatabase ya esta sellada0011/72 tablas/12 releases terminales, nunca es instalacion virgen.** Corte2 requiere nueva autorizacion y captura visible propia; paquete dry-run sin firma/no entrega cliente homologada. El cierre F12 siguiente sigue siendo historico vigente de dominio, no cierre de este bloque final.

**F12 cerrada local/sintetico tras release0011 (2026-11-26).** [Cierre vigente y evidencia](docs/03-estado-actual-y-roadmap.md#cierre-f12-tras-release0011-2026-11-26) sustituye los estados historicos siguientes: UUID4 aprobadas/26.74s y PG1 completo753 aprobadas/0 fallidas/858.01s; release0617294b-4ae0-4c81-b6a6-d13949467736 complete/succeeded/version2/F12_LOCAL_VERIFIED. Head0011/72 tablas/12 releases terminales,67 tablas y valores historicos preservados/cinco nuevas vacias; tres backups/restores aislados reales con seguridad/grants/boveda aprobados. Cero UUID/sellos F8-F12/mantenimiento. API18636/127.0.0.1:8000 sin PGPASSWORD y Angular21/F12 https://localhost:8443 actualizados: salud200/200/403, bundle/rutas/chunks/proxy200/TLS estricto con el mismo certificado y8445 cerrado.0011 ya inmutable, no repetir apply/gates ni administrar sin nueva autorizacion/captura propia. F8-F12 cerradas localmente, no homologacion cliente/AV/proveedores/agente/custodia ni cierre total del proyecto; Wizard/empaquetador in-house diferidos a trabajo final separado post-F12. Confianza del autofirmado en navegador integrado sigue pendiente, sin bypass ni cambio de confianza global.

**F12 Corte2 detenido antes de PG1/release; correccion integral local validada.** [Estado rector](docs/03-estado-actual-y-roadmap.md#f12-corte2-bloqueado-en-jsonb-y-correccion-integral-local-2026-11-26): UUID/protecciones2 aprobadas/2 fallidas por binding JSON null en imports; corregido a SQL NULL sin relajar constraints, con negativos de alcance/diagnostico. PG0646/107 omitidas/Ruff/pip aprobados; manifiesto nuevo con tests/huella5c79247dbdf37744f87e18ec325bad2d743455c6352d61ddd3063749ac250680. Origen0010/67 tablas/11 terminales/cero UUID y sellos/mantenimiento;0011 no aplicada en origen/API-UI no reiniciadas. Nueva captura visible F12 y confirmacion para reanudar gates completos; F12 abierta/Wizard-empaquetador post-F12.

**F12 Corte2 detenido antes de PG1/release; fixture corregido localmente.** [Estado rector](docs/03-estado-actual-y-roadmap.md#f12-corte2-bloqueado-en-fixture-y-corregido-localmente-2026-11-26): caso UUID de migracion/no-op/preservacion aprobo, pero etapa completa fallo por setup HTTP405. Correccion de tests PUT/versiones actuales aprobada en PG0640/107 omitidas/Ruff/pip; produccion/huella Corte1 intactas. Origen0010/67 tablas/11 terminales/cero UUID/sellos/mantenimiento, API-UI no reiniciadas y0011 no aplicada en origen. Esperar captura F12 nueva visible y confirmacion para retomar los gates completos; F12 no cerrada/Wizard-empaquetador post-F12.

**F12 Corte2 pendiente tras recuperar PostgreSQL.** [Estado rector](docs/03-estado-actual-y-roadmap.md#f12-preflight-de-corte2-y-recuperacion-puntual-pid27420-2026-11-26): preflight encontro cluster detenido/PID27420; contingencia puntual autorizada y consumida con backup privado/doble verificacion, init-dev/check aprobados. Origen0010/67 tablas/11 releases terminales confirmado READ ONLY, cero UUID/sellos/mantenimiento y0011 no aplicada; API8000/UI8443 no reiniciadas. Corte1/huella intactos. Esperar nueva captura F12 visible y confirmacion antes de UUID/PG1/release; F12 no cerrada/Wizard-empaquetador post-F12.

**F12 Corte1 implementado y validado localmente, sin aplicar0011.** [Estado y siguiente paso](docs/03-estado-actual-y-roadmap.md#f12-corte1-implementado-y-validado-localmente-2026-11-26): imports CSV/XLSX con staging cifrado/dry-run/commit, reportes finales PDF/XLSX y consola avanzada en codigo. PG0639/107 omitidas/Ruff/pip, Angular224/build433.28kB/visual34 capturas1280-360 aprobados; gate de build acreditado via Architect porque el CLI dejaba procesos abiertos. Cero sellos F8-F12/8445/mantenimiento; protegidos y55 pins/hashes previos intactos, sin reinicios8000-8443 ni SQL de origen. Listo para nueva captura visible/confirmacion antes de Corte2; no significa F12 migrada ni proveedor/AV/agente homologados. F8-F11 cerradas, origen conocido0010/67 tablas/11 terminales; Wizard/empaquetador post-F12.

**F12 autorizada en dos cortes; Corte1 en curso/no listo.** [Acta24](docs/03-estado-actual-y-roadmap.md#24-f12-autorizada-en-dos-cortes-2026-11-26): imports CSV/XLSX dry-run/commit, reportes PDF/XLSX y consola avanzada;0011 propuesta sin aplicar. Excepcion Python minima aprobada con hashes,55 pins previos preservados. Sin PG1/UUID/admin/captura/reinicios8000-8443 en Corte1; F8-F11 cerradas/origen conocido0010/67 tablas/11 releases terminales. Wizard/empaquetador diferidos al cierre final post-F12, no habilitacion ni homologacion por documentarlo.

**F11 cerrada local/sintetico tras recuperacion04.** [Cierre y evidencia](docs/03-estado-actual-y-roadmap.md#cierre-f11-tras-recuperacion-intento04-2026-11-26): restores reales recorded/terminal, release succeeded/complete/version2 en0010/67 tablas/11 releases terminales. API127.0.0.1:8000 sin PGPASSWORD/live-ready200/ready403 sin token; HTTPS8443 y bundle200 con certificado local validado/8445 cerrado. Mantenimiento retirado por driver/cero UUID y sellos/originales preservados. El navegador integrado aun requiere confiar en el certificado autofirmado; no se modifico la confianza del sistema. F12 sigue bloqueada sin autorizacion/Setup Wizard-empaquetador posteriores a F12; no homologacion cliente/proveedores por cierre local.

**F11: preparacion integral04 aprobada localmente, no cierre.** [Auditoria, huella y comando](docs/03-estado-actual-y-roadmap.md#preparacion-f11-intento04-con-auditoria-integral-2026-11-26):167 pruebas/Ruff/pip aprobados; cuatro objetos conocidos corregidos y catalogo/dump/permisos/boveda auditados en READ ONLY. ACL/seguridad y guardas pre-CAS reforzadas. Sin nuevo bloqueo cosmetico confirmado; restores/terminal reales pendientes de nueva captura visible y confirmacion. Mantenimiento intacto/API detenida/cero sellos y UUID/evidencia preservada; F11 abierta/F12 bloqueada/Setup Wizard-empaquetador posteriores a F12.

**F11: intento03 ejecutado y bloqueado, no cierre.** [Evidencia vigente](docs/03-estado-actual-y-roadmap.md#recuperacion-f11-intento03-bloqueada-en-indice-f8-2026-11-26): before restaurado sin upgrade y recorded rechazo uq_f8_local_kind; ambos DDL saneados evidencian casts de array completo frente a casts por elemento no admitidos en F8. Sin CAS/terminal/API; release validation/running/version1 en0010/67 tablas/11 releases. Mantenimiento intacto/cero UUID y sellos, evidencia preservada; nueva decision y validacion antes de otra captura/recovery. F12 bloqueada/Setup Wizard-empaquetador posteriores a F12.

**F11: preparacion03 aprobada localmente, recuperacion pendiente.** [Estado rector](docs/03-estado-actual-y-roadmap.md#preparacion-f11-intento03-con-diagnostico-ddl-2026-11-26):135 pruebas/Ruff/pip aprobados; equivalencia de casts constantes limitada al indice F11 y diagnosticos DDL saneados. Dump/catalogo actuales coinciden, no reconstruyen el destino02 eliminado. Nueva huella/comando03 documentados; esperar captura visible del titular y confirmacion, sin ejecutar recovery ni abrir API. Mantenimiento intacto/cero sellos/0010 inmutable/F11 abierta/F12 bloqueada/Setup Wizard-empaquetador posteriores a F12.

**F11: intento de recuperacion02 bloqueado, no cierre.** [Evidencia vigente](docs/03-estado-actual-y-roadmap.md#recuperacion-f11-intento02-bloqueada-en-indice-2026-11-26): before restaurado sin upgrade, recorded rechazo definicion de uq_f11_provider_name_scope antes de CAS/terminal. Release sigue validation/running/version1 en0010/67 tablas/11 releases; mantenimiento intacto/API8000 detenida/cero UUID y sellos confirmados. Sin reaplicar0010 ni sondeos HTTP de cierre; nueva decision y captura antes de reintentar. F12 bloqueada/Setup Wizard-empaquetador posteriores a F12.

**F11: correccion local validada, sin nueva recuperacion.** [Plan vigente y nueva huella](docs/03-estado-actual-y-roadmap.md#comparador-f11-corregido-y-validado-localmente-2026-11-26):96 pruebas locales/Ruff aprobados, normalizacion de arrays limitada a dos indices/dos triggers con catalogo y guardas estrictos. Mantenimiento intacto/API8000 detenida/cero sellos F8-F11; sin escrituras/restores ni nueva captura. Esperar entrada visible del titular antes de recover;0010 inmutable/F11 no cerrada/F12 bloqueada/wizard-empaquetador posteriores a F12.

**F11: recuperacion ejecutada y bloqueada, no cierre.** [Evidencia vigente](docs/03-estado-actual-y-roadmap.md#recuperacion-f11-bloqueada-en-recorded-2026-11-26): restore before sin upgrade aprobado; recorded rechazo comparacion indexes/triggers, sin CAS ni terminal. Propia release sigue validation/running/version1 en0010/67 tablas/11 releases. Mantenimiento presente/API8000 detenida/cero UUID y sellos F8-F11 confirmados; evidencia original intacta. No reaplicar0010 ni afirmar salud/cierre; nueva decision y captura antes de reintentar. F12 bloqueada/Setup Wizard-empaquetador posteriores a F12.

**F11: contingencia preparada, no ejecutada.** [Plan y comando acotado](docs/03-estado-actual-y-roadmap.md#preparacion-de-contingencia-f11-sin-ejecucion-2026-11-26):59 pruebas locales y Ruff focal aprobados, evidencia original conservada. Causa exacta pendiente de discriminacion; sin nueva captura/SQL/UUID/recovery ni reapertura. Mantenimiento presente/API8000 detenida/sellos F8-F11 ausentes; esperar decision de ejecucion y captura visible nueva, sin repetir0010. F11 no cerrada/F12 bloqueada.

**F11 en contingencia tras aplicar0010 (2026-11-26), no cerrada.** [Evidencia vigente](docs/03-estado-actual-y-roadmap.md#release-f11-bloqueada-tras-aplicar0010-2026-11-26): UUID2 aprobadas/26.99s y PG1 **536 aprobadas/0 fallidas/918.73s**. API drenada; release2fa9dc8d-7028-4f24-8000-f468897b0bb4 fallo durante etapa recorded tras backup/restore before aprobado y migracion/no-op. Origen verificado0010/67 tablas/11 releases (9 succeeded/1 failed/1 running); F11 validation/running/version1, mantenimiento conservado/API8000 detenida. Cero UUID/sellos F8-F11, nueve tablas nuevas vacias/raiz y hash before comprobados. No cierre/reinicio/retirada de mantenimiento ni repetir driver source0009;0010 ya inmutable. Recuperacion requiere decision explicita y nueva captura, no renovar/reutilizar sellos. Sustituye estados inferiores en lo actualizado; F8-F10 cerradas/F12 bloqueada/wizard y empaquetador despues de F12.

**F11: PG1 bloqueado y correcciones locales verificadas (2026-11-26), sin cierre.** UUID previo2 aprobadas/28.41s; PG1 previo528 aprobadas/7 fallidas/865.64s, sin drenaje/release. Corregidos IP del fixture de keys, CHECK cerrado de auditoria en0010 y contexto/orden temporal del test webhook; PG0 completo433 aprobadas/103 omitidas/12 advertencias/15.44s, Ruff/pip/diff aprobados. Sellos F8-F11/mantenimiento/index.lock/perfiles F11 ausentes; venv compilador temporal retirado, evidencias conservadas. Sin conexiones PG ni cambios de servicios en esta correccion; ultimo origen comprobado0009/58 tablas/10 releases,0010 sin aplicar. Nueva captura explicita en `OCOTE F11: credencial administrativa` antes de UUID/PG1 y release solo si aprueban. [Acta23](docs/03-estado-actual-y-roadmap.md#pg1-f11-bloqueado-y-correcciones-locales-2026-11-26) sustituye los resumenes F11 inferiores en lo actualizado; F8-F10 cerradas/F12 bloqueada/wizard y empaquetador despues de F12.

**F11 en implementacion parcial (2026-11-26), no migrada ni cerrada.** [Acta23](docs/03-estado-actual-y-roadmap.md#23-f11-autorizada-inicio-y-dependencias) gobierna. Backend/API/worker y UI21 presentes; evidencia previa PG0:406 aprobadas/94 omitidas,152 F11 focales, Angular213/213 ChromeHeadless/build432.79kB iniciales/Ruff/pip aprobados. Driver visual reparado y matriz aislada aprobada:68 capturas1280/360 CSS/142 peticiones API interceptadas/cero errores;8445 cerrado, sin powershell.exe. Paso limitado a driver/nueve documentos, sin BD real/captura administrativa/UUID/PG1/release/reinicio8000-8443. Flags no habilitables; compatibilidad workers previos0010/herramientas/gates/semantica PG pendientes. Excepcion Python conserva47 pins/ocho adiciones con hashes. F8/F9/F10 cerradas/origen conocido20261126_0009/58 tablas/10 releases;67 proyectadas,0010 no aplicada. Archivos protegidos intactos, no artefacto0010/worker contra0009 ni administracion antes de gates, sin reutilizar/renovar sellos. F12 bloqueada/Setup Wizard y empaquetador in-house posteriores a F12; sin Bitbucket/sync calendario ni homologacion.

**F10 cerrada local/sintetico (2026-11-26).** Ensayo UUID0008->0009/no-op/protecciones2 aprobadas/12.32s; PG1 final **346 aprobadas/0 fallidas**,776.26s. Release2dba12c3-8b0e-4ea5-95c0-99857261562f aplicada: head20261126_0009/58 tablas/10 releases terminales, datos previos preservados y ocho tablas nuevas vacias/sin seeds. Tres backups/restores aislados/grants/boveda/no-op verificados; cero UUID/sin mantenimiento y relevos F8/F9/F10 revocados/ausentes. API actualizada127.0.0.1:8000 live/ready200 y ready403 sin token; Angular21/F10 en https://localhost:8443 con proxy200/bundle/chunks comprobados,8445 cerrado; sin PGPASSWORD y SSL/AUTH_ORIGIN/Secure intactos. [Cierre y evidencia de acta22](docs/03-estado-actual-y-roadmap.md#cierre-f10-tras-la-release0009).0001..0009 inmutables: no repetir apply0009 ni administracion sin nueva autorizacion/captura visible. Estados F10 inferiores anteriores son historicos en lo sustituido. No homologacion cliente/proveedor; cargas cerradas, F11..F12 bloqueadas y wizard/empaquetador posterior a F12.

**F10 abierta: primer PG1 bloqueado antes de release (2026-11-26).** Ensayo UUID0008->0009/no-op/protecciones:2 aprobadas. PG1:342 aprobadas/3 fallidas/881.35s; no drenaje ni release. Tres fallos corregidos localmente sin ampliar grants ni alterar0008; PG0 actualizado252/94 omitidas/Ruff/pip limpios. Origen verificado0008/50 tablas/9 releases, cero UUID/sin mantenimiento y relevos F8/F9/F10 revocados/ausentes; API live/ready200 y ready403 sin token. Nueva captura privada visible F10 necesaria, sin renovacion silenciosa. [Evidencia vigente](docs/03-estado-actual-y-roadmap.md#ensayo-postgresql-f10-bloqueado-antes-de-release); los pendientes de captura/pruebas inferiores son historicos en lo sustituido. F11..F12 bloqueadas y wizard/empaquetador posterior a F12.

**Avance tecnico F10, previo a administracion (2026-11-26).** Backend/API/worker/Angular y revision0009 implementados en codigo, no aplicados. PG0:251 aprobadas/94 omitidas, Ruff/pip limpios; Angular192/192/build431.22kB iniciales; visual sintetico38 capturas1280/360 CSS,78 peticiones interceptadas/cero errores y preview detenido. La BD conserva el origen F9 conocido0008/50 tablas/9 releases; no se ha capturado credencial F10 ni ejecutado UUID/PG1/release. [Acta22](docs/03-estado-actual-y-roadmap.md#avance-tecnico-f10-previo-a-administracion) contiene evidencia, herramientas propias y limites. No proveedores reales homologados.

**F10 autorizada/en curso (2026-11-26), no cerrada ni migrada.** SMTP/Slack/Teams/Telegram, notificaciones/preferencias/reglas y feeds firmados; nueva0009 aditiva propuesta, ocho tablas nuevas sin seeds/flags precargados. F8/F9 cerradas y origen0008/50 tablas/9 releases preservado. Boveda write-only/pruebas vivas explicitas/flags fail-closed, gates locales y nueva captura DPAPI F10 antes de UUID/PG1/release. Estado/contrato en acta22; bloqueos F10 inferiores historicos, F11..F12 bloqueadas y wizard/empaquetador despues de F12. No repetir apply0008.

**F9 cerrada local/sintetico (2026-11-26).** UUID0007->0008->no-op/preservacion/protecciones2 aprobadas/13.01s y PG1 final294 aprobadas/0 fallidas/528.27s, una advertencia conocida. Release bf0b4ae8-d7c4-41d4-aeaf-41f64cc19723 aplicada: head0008/50 tablas/9 releases terminales, datos previos preservados,18 tablas nuevas vacias/sin seeds. Tres backups/restores UUID, grants/boveda/no-op verificados; cero UUID/sin mantenimiento y ambos sellos revocados/ausentes. API127.0.0.1:8000 live/ready200; Angular21/F9 en https://localhost:8443 y proxy ready200, bundle/chunk F9 comprobados,8445 cerrado; arranque sin PGPASSWORD y AUTH_ORIGIN/SSL/Secure intactos. PG0 previo210/84 omitidas/Ruff/pip y Angular186/build/visual38 previos conservados. Evidencia privada4b8ff633-7a73-43f3-af0e-cfb7c29c7b2c/acta21.0008 aplicada es inmutable; no repetir apply ni administracion sin nueva autorizacion/captura privada explicita. Referencias inferiores a pendientes/resultados anteriores son historicas. No homologacion cliente; F10..F12 bloqueadas y wizard/empaquetador posterior a F12.

**Drenaje F9 nativo verificado, release pendiente:** PowerShell sigue bloqueado y ya no es dependencia de f9_local. Tabla TCP y handle Win32 validan listener127.0.0.1:8000, identidad/factory/directorio del checkout y carreras antes de terminar el proceso. Nueve pruebas unitarias/Ruff aprobados, propiedad API real verificada sin detenerla; PG0 actualizado207/84. El preflight inicial rechazo el comando factory y revoco ambos relevos; nueva captura privada explicita necesaria, nunca renovacion silenciosa. Preview8445 cerrado; PG1/release aun pendientes.

**F9 autorizada/en curso, no cerrada:** [acta F9](docs/03-estado-actual-y-roadmap.md#21-f9-autorizada-ejecucion-en-curso). Codigo backend/API/Angular21 y herramientas propias de ensayo/release/worker/visual implementados, aun sin validacion F9 en PostgreSQL real. PG0:198 aprobadas/84 omitidas; Ruff/pip aprobados; Angular186/186, build421.93kB iniciales y visual38 capturas1280/360 CSS aprobados. El ensayo UUID inicial fallo antes de conectar como administrador; ambos relevos revocados. Pendientes ensayo0007->0008->no-op/protecciones, PG1 y release controlada tras una unica captura privada final. Origen conocido0007/32 tablas/8 releases, sin seeds ni migracion F9; F8 cerrada. Sustituye solo el bloqueo F9 anterior; F10..F12 y wizard/empaquetador siguen bloqueados.

**F8 cerrada local/sintetico:** release0007 aplicada y **PG1 final223 aprobadas/0 fallidas**,596.53s/una advertencia conocida. [Acta F8 y cierre verificable](docs/03-estado-actual-y-roadmap.md#estado-f8-tras-la-release0007). Ajuste del flush transaccional aprobado, sin commits adicionales ni DDL. Las32 tablas/configuracion/instancia/raiz y codigo durante PG1 intactos; head0007/8 releases terminales, cero UUID restantes. Relevo revocado inmediatamente y ausente; API127.0.0.1:8000 live/ready y https://localhost:8443 en200. PG0 previo147/76 omitidas, Ruff/pip aprobados; Angular175/build/visual1280-360 CSS previos conservados. Centro configuracion/logos/branding/calendarios/S3/Azure implementado; proveedores/custodia/ClamAV reales pendientes y cargas cerradas, no homologacion cliente.0001..0007 inmutables, no repetir apply0007; otra operacion administrativa exige autorizacion y nueva captura privada. Resto F9..F12 sin autorizacion; wizard/empaquetado despues de F12. Estados F7/F6 siguientes historicos.

Estado vigente2026-11-25: **incremento F7 acotado implementado, migrado y verificado local/sintetico**; [acta y limites](docs/03-estado-actual-y-roadmap.md#cierre-del-incremento-f7-acotado). Head20261125_0006,26 tablas contando Alembic,siete releases y datos anteriores preservados. Boveda AES-256-GCM/DPAPI write-only, custodia cliente y almacenamiento local/ClamAV verificados en BD con API/consola Angular; sin proveedores ni custodios ficticios, cargas aun cerradas. PG0:105 aprobadas/73 omitidas; PG1:178 aprobadas; Angular171/171/build/visual1280 y360 CSS, Ruff/pip aprobados. API activa127.0.0.1:8000, live/ready correctos; relevo administrativo eliminado. Angular21 LTS, audit0 criticas/altas y21 moderadas pendientes. Setup Wizard e instalador/empaquetador in-house diferidos al cierre final posterior a branding/F8..F12; esas fases siguen bloqueadas. No entrega cliente homologada ni cierre total del proyecto. Los inventarios F6/documentales siguientes son antecedentes, no sustituyen esta acta.

Gestion de Planes con horizontes configurables, Ejecucion Operativa y Evaluacion Gerencial. Monorepo ocoteApp: Angular21 SPA/SCSS en raiz y backend Python3.12 + FastAPI + SQLAlchemy2.0 + Alembic.

Planes y objetivos admiten start_date/due_date/horizon_type: anual, semestral, trimestral, mensual o personalizado, incluidos cruces de anio. El nombre tecnico annual_plans no limita el calendario ni impone un solo plan por anio. Reglas y metricas canonicas en la SDD.

## Retomar el proyecto

Leer [AGENTS.md](AGENTS.md), entrada comun para desarrolladores y agentes de IA, y despues:

1. [docs/01-spec-driven-development.md](docs/01-spec-driven-development.md): alcance, reglas, contratos, aceptacion e identidad visual OCOTE.
2. [docs/02-arquitectura.md](docs/02-arquitectura.md): arquitectura, seguridad y modelo de datos.
3. [docs/03-estado-actual-y-roadmap.md](docs/03-estado-actual-y-roadmap.md): evidencia F0-F6, F7 bloqueada y fases empresariales F8..F12 propuestas.
4. [docs/04-entorno-y-portabilidad.md](docs/04-entorno-y-portabilidad.md): PostgreSQL, credencial exclusivamente local, Git y otra computadora.
5. [docs/05-paquetizacion-instalacion-y-actualizaciones.md](docs/05-paquetizacion-instalacion-y-actualizaciones.md): paquete cliente, instalaciones local/nube, bootstrap, exports/integraciones y protocolo central de release/contingencia.

Estado al 2026-11-25 local: **F6 autorizada, implementada y migrada local/sintetico**, [evidencia y limites](docs/03-estado-actual-y-roadmap.md#17-analitica-evaluaciones-y-exports-f6-local-2026-11-25). Analitica, evaluacion departamental y exports internos JSON/CSV;30 pruebas backend F6 y164 ChromeHeadless correctas. Head20261125_0005,19 tablas de dominio/20 contando Alembic y seis releases terminales; datos previos/bootstrap/configuracion conservados. Sin seeds ni datos sinteticos insertados en origen. Cierre operativo F5 y aceptacion del operador pendientes; almacenamiento/ClamAV reales pospuestos, cargas cerradas. Excepciones D06 sin suplente y D07 soporte Angular/61 alertas extendidas a F6 hasta **2026-12-24**, responsable LUIS ANGEL VALLEJO - DESARROLLADOR; solo Windows/PG18.4 local/loopback/sintetico. F7 bloqueado; no produccion/nube.

Base documental2.1:19 tablas de dominio implementadas y permisos por rol/alcance. D03/D08 y RN-06 ratificados: pesos iguales, cohorte por original_due_date, calendario manual, sin ranking ni nota compuesta; finales inmutables al corte real. Colaborador sin analitica/evaluaciones/exports; lider solo departamento y finales propias. Integraciones externas fuera de MVP. America/Mexico_City solo bootstrap; D05/D06 son base/objetivos de diseno, no SLA ni aprobacion productiva.

Cliente objetivo: PostgreSQL 18 local portable/contenedor o gestionado remoto; guia 05 exige roles separados, TLS/red/pooling, paquete firmado, backup y restore ensayados. No hay proveedor/SO cliente homologado ni instalador/ocote-admin disponible; no usar helper de desarrollo para produccion o nube.

## Evolucion empresarial documentada

Solo especificacion futura: RF-16..35, RN-08..20, D09..16 y47 tablas nuevas proyectadas, ninguna creada. [Contratos y formularios](docs/01-spec-driven-development.md#8-evolucion-empresarial-propuesta), [modelo/grants](docs/02-arquitectura.md#8-arquitectura-empresarial-proyectada) y [fases/DoD](docs/03-estado-actual-y-roadmap.md#18-evolucion-empresarial-documental) son la fuente normativa; no paridad de mercado ni funcionalidades anunciadas como disponibles.

Configuracion Total en PostgreSQL tras conectar: politicas/limites/flags/branding, storage/antivirus, correo/chat, SSO e integraciones versionados desde UI. Boveda AES-256-GCM y secretos write-only, nunca GET en claro. Unica excepcion inevitable: bootstrap minimo de conexion/CA inicial/credenciales por rol y raiz MASTER_ENCRYPTION_KEY generada por instalador, sellados en almacen SO fuera de BD. Cero archivos operativos editables, no cero archivos fisicos. El .env/CLI actual permanece intacto hasta migracion F7 autorizada; no existe todavia el [wizard cliente](docs/05-paquetizacion-instalacion-y-actualizaciones.md#9-entrega-empresarial-sin-archivos-operativos).

Orden recomendado: **F7** endurecimiento, instalador y PG flexible -> **F8** configuracion ampliada/branding/storage -> **F9** calendarios/dependencias/plantillas/campos/colaboracion/busqueda -> **F10** notificaciones/correo/chat/feeds -> **F11** SSO/DevOps/API scopes/webhooks/calendarios externos -> **F12** importacion dry-run/reportes/consola avanzada. Cada fase requiere autorizacion propia, seguridad/aceptacion y evidencia nueva; F7 sigue bloqueada. Retencion no habilita borrar historia/evidencia/fotos y ninguna integracion altera RN-03/RN-06.

Esta ampliacion no ejecuta BD/servidores/proveedores ni modifica codigo, scripts, lock, utilidades F1-F6 o cinco migraciones aplicadas incluida0005. [Portabilidad futura](docs/04-entorno-y-portabilidad.md#9-portabilidad-empresarial-proyectada) exige restauracion aislada con objetos y claves; no copiar cluster/secretos del desarrollador ni usar credencial publica para cliente.

## Base de datos local

Binarios en database/postgres/bin, cluster mayor 18 en database/data y logs en database/logs. NO vienen en Git: en otra PC seguir la guia de portabilidad antes de ejecutar el helper. No inicializar encima de data existente.

En Bash/Git Bash, desde raiz, para el desarrollo local con la credencial conocida descrita en la guia:

```bash
bash scripts/init-dev.sh --check
```

Si esta detenido o falta ocoteAppDatabase, el script puede arrancar y crear solamente lo que falta:

```bash
bash scripts/init-dev.sh
```

Host fijo 127.0.0.1, puerto 5432; conserva el nombre con mayusculas y no renombra bases previas. init-dev usa PGPASSWORD o fallback conocido EXCLUSIVO local y muestra backend/.venv, backend/alembic y node_modules; no instala, migra, hace seeds, resetea o restaura. Para PGPASSFILE sin fallback usar el helper inferior segun la guia. [.env.example](.env.example) no contiene secretos y no se carga automaticamente.

Cada release local/gestionada sigue [guia 05, seccion 7](docs/05-paquetizacion-instalacion-y-actualizaciones.md#7-actualizacion-controlada): lock/mantenimiento sin escritores, backup automatico/restore aislado, Alembic versionado, seeds conservadores e integridad/smoke; reapertura o contingencia aprobada. release_history registra intentos, alembic_version revision. No DDL manual/create_all/stamp ni confundir retoma con migracion; actualizador aun inexistente.

## Verificacion

```bash
bash -n scripts/init-dev.sh
bash -n scripts/db-start.sh
node --test scripts/db-start.test.cjs
git diff --check
```

Los tests del helper usan mocks y carpetas temporales, no el cluster real. Requieren Node 22.x/Bash en el entorno actual; no certifican otros SO, seguridad de produccion ni funcionalidad de negocio.

El cierre F1 verifico 33 pruebas backend (7 PostgreSQL), lint/pip check, backup/restore y dos nuevos no-op sin mutar historia; build produccion Angular y 6 pruebas ChromeHeadless, peers completos sin problemas. La auditoria npm reporto 61 alertas, no corregidas ni cubiertas por el build: aceptacion temporal separada en acta F1. Los 16 mocks previos no se reejecutaron: sus helpers no cambiaron. Comandos backend y resultados en el roadmap y README del backend.

F2 verifico **58 pruebas backend**, Ruff/pip check, upgrade/no-op y tres restores aislados; sin opt-in, 33 passed/25 skipped. Referencias/JSON/fences de documentacion validos, revision F1 y package-lock intactos. No build/tests Angular repetidos ni remediacion de D07; diagnostico de editor rootDir/TS6 en tsconfig no modificado registrado en acta F2.

## Frontend F4-F6 local

Node compatible con Angular 18.2 y npm; dependencias y lockfile conservados. No ejecutar npm ci salvo instalacion necesaria y revisada bajo D07. Usar la API local existente en 127.0.0.1:8000; [arranque backend](backend/README.md#salud-y-arranque) solo si no esta ya activa y esta autorizado. No repetir bootstrap ni cambiar AUTH_ORIGIN para sortear errores.

```bash
npm start -- --host 127.0.0.1 --port 8443 --ssl --no-open
npm run build
CHROME_BIN='C:/Program Files/Google/Chrome/Application/chrome.exe' npm test -- --watch=false --browsers=ChromeHeadless --progress=false --reporters=dots
```

Abrir **https://localhost:8443/login**, no la URL con IP: es el origen HTTPS exacto ya configurado por el operador. [proxy.conf.json](proxy.conf.json) conserva Origin y envia /api a loopback:8000. El certificado autofirmado de ng serve requiere confianza/aceptacion local del operador; no cambiar cookies Secure ni afirmar TLS productivo. HTTP:4200 no sirve para probar sesion. Solo loopback, sin red compartida.

Access/CSRF solo memoria, refresh HttpOnly del navegador, Web Locks obligatorios para rotacion entre pestanas; sin Web Locks falla cerrado. Guardas y acciones siguen auth/me, sin sustituir el alcance del servidor. Administracion presenta estado incompleto y formularios vacios, nunca configura por defecto. UI conserva originales/versiones y un 409 requiere descartar/recargar explicitamente. Tema/fuentes/licencias F4 se reutilizan. Kanban conserva columnas vacias y ofrece arrastre y boton equivalentes; Timeline muestra fechas inclusivas/original/cierre y tabla, sin editar por drag. Evidencias se adjuntan explicitamente en detalle y se descargan como adjuntos; sin DELETE. [Configuracion privada y limites](backend/README.md#evidencias-y-vistas-f5).

## Diagnostico Operativo Local

La [revision de habilitacion operativa del 2026-11-25](docs/03-estado-actual-y-roadmap.md#15-diagnostico-de-habilitacion-operativa-2026-11-25) confirma que capturar parametros y catalogos no basta si una etapa activa no tiene camino a la terminal. Configuracion muestra el motivo especifico (`workflow_error`) y accesos a Etapas/Transiciones, sin crear aristas ni roles por defecto. El titular decidio completar el grafo desde la UI; ese incremento no modifico su configuracion. Ver runbook para el orden plan/objetivo/activacion/tareas y el requisito independiente de almacenamiento/ClamAV para etapas con evidencia. La autorizacion posterior F6 no cierra esa aceptacion ni habilita F7.

La [revision de tablas y evidencia](docs/03-estado-actual-y-roadmap.md#16-paginacion-de-tablas-y-evidencia-explicita-2026-11-25) agrega cinco filas iniciales y selector 5/10/20/50 a todas las tablas, incluidos subtareas y Timeline, con primera/anterior/siguiente. La transicion distingue archivos ya adjuntos, selector vacio y cargas sin configurar; nunca omite evidencia. Se conservan avance RN-03 y Kanban, sin imponer cinco etapas ni cambiar el grafo del titular. Verificados 154 tests Angular, build y revision sintetica a 1280/360px CSS; no cambios backend/migraciones ni aceptacion operativa real implicita.

## Siguiente fase

Operador acepta los recorridos F4-F6 con su sesion/alcance: /analitica y /evaluaciones, filtros, cortes y denominadores, borrador/recalculo/final con conclusion y descargas. Sin periodos/evaluadores por defecto. Confirmar [custodia/configuracion](backend/README.md#bootstrap-y-configuracion-f2) sin sobrescribir; almacenamiento externo y ClamAV mantenido siguen pendientes de configuracion/ensayo real autorizado antes de habilitar cargas. **F7 requiere autorizacion nueva**. Conservar RN-07 y excepciones hasta2026-12-24 sin renovacion automatica. No repetir apply F5/F6 ni comandos historicos; usar solo ensayo F6 UUID aislado del runbook con autorizacion PG.
