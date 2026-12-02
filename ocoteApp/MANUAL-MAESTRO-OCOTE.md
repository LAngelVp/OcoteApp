# MANUAL MAESTRO OCOTE

## Alcance, fecha y forma de usarlo

Documento temporal integral para **Comerciante/Proveedor**, **Usuario Final/Administrador** y **Desarrollador/Relevo**. Corte documental: **1 de diciembre de 2026**, rama `feature/desktop-app`, revisión inspeccionada `9e50362`.

Este manual se redactó mediante inspección de archivos, sin ejecutar sus órdenes de instalación, pruebas de negocio, compilación, firma, servicios o base de datos. **Los comandos siguientes son instrucciones para futuras operaciones autorizadas, no acciones realizadas al elaborar este documento.** Un manual no concede permisos administrativos ni renueva las autorizaciones anteriores.

La raíz operativa es `C:\Users\XML0234\Documents\personal\productividad-app\ocoteApp`. La raíz Git real es su carpeta padre, `C:\Users\XML0234\Documents\personal\productividad-app`; por eso Git puede mostrar rutas con el prefijo `ocoteApp/`. Salvo indicación contraria, todos los comandos de desarrollo se ejecutan **dentro de `ocoteApp`**. Este archivo se coloca allí, junto a `AGENTS.md` y `package.json`.

Fuentes inspeccionadas: [AGENTS.md](AGENTS.md), [SDD](docs/01-spec-driven-development.md), [arquitectura](docs/02-arquitectura.md), [estado y roadmap](docs/03-estado-actual-y-roadmap.md), [entorno](docs/04-entorno-y-portabilidad.md), [entrega y actualizaciones](docs/05-paquetizacion-instalacion-y-actualizaciones.md), [guía desktop](desktop/README.md), el código actual de empaquetado, bootstrap, instalación, validación de archivos y catálogo de módulos; también las copias externas de `release.sh` y `ocote-cliente.cmd` en `C:\Users\XML0234\OCOTE-Releases`.

**Cómo resolver antecedentes contradictorios:** los documentos conservan historia. El acta32 y el encabezado vigente de AGENTS prevalecen para Punto4; el contrato16 gobierna el instalador offline. Las menciones antiguas a Angular18, once revisiones, Python del sistema para el nuevo escritorio o Punto4 pendiente no describen el estado actual. No se modificaron esos documentos para producir este manual.

**Aclaración del pendiente solicitado:** Punto4 ya figura implementado y validado localmente, no pendiente de programación. Siguen pendientes su comprobación en el piloto, los insumos offline reales, el EXE nuevo y la homologación cliente. No se debe repetir trabajo ni prometer entrega productiva basándose solo en pruebas simuladas.

Índice:

1. [Visión, producto y enfoque comercial](#bloque-1-vision-producto-y-enfoque-comercial).
2. [Empaquetado y generación de entregables](#bloque-2-empaquetado-rutas-y-generacion-de-entregables).
3. [Instalación, configuración y uso](#bloque-3-instalacion-configuracion-y-uso).
4. [Continuidad técnica y relevo](#bloque-4-continuidad-tecnica-y-relevo).
5. [Hoja rápida de referencia](#bloque-5-hoja-rapida-de-referencia).

---

## BLOQUE 1: VISION, PRODUCTO Y ENFOQUE COMERCIAL

### 1.1. Por qué creé OCOTE

> OCOTE nació de una necesidad personal: quería un gestor de proyectos propio donde pudiera estructurar mis planes, objetivos, tareas y subtareas, pero sobre todo, medir la calidad real de mi trabajo y mi desempeño con base en los tiempos de entrega. Buscaba visualizar con claridad cada periodo mediante tableros Kanban y líneas de tiempo (Timeline), sin perder de vista lo que realmente se había comprometido.
>
> Con el paso del tiempo y el uso diario, la herramienta fue evolucionando. Incorporé funciones para colaborar entre personas y otras capacidades que se presentan a lo largo de este documento. En ese proceso surgieron dos preguntas que definieron el rumbo del proyecto: *¿y si la diseño para instalarse en un servidor y operar de forma multiusuario con todo un equipo?* y *¿qué pasa si quiero usarla de manera local en mi propio dispositivo para gestión personal?*
>
> *Así fue como comenzó este desarrollo. Porque trabajar mucho no significa que estés trabajando correctamente.*

OCOTE organiza compromisos, ejecución y evaluación con trazabilidad. Distingue **etapa**, **avance** y **puntualidad**: tener100% de avance no cierra automáticamente una tarea. Conserva el compromiso original aunque se apruebe una fecha nueva. Planes y objetivos admiten periodos anuales, semestrales, trimestrales, mensuales o personalizados, incluso entre años; no hay una limitación de un plan por año.

La medición no es un ranking automático de empleados ni una calificación compuesta de personas. Las evaluaciones gerenciales usan una fotografía final del periodo y denominadores definidos, no una reinterpretación posterior de resultados para que parezcan mejores.

### 1.2. Catálogo completo y problema que resuelve

La fuente actual es `MODULES` en [backend/app/schemas/enterprise.py](backend/app/schemas/enterprise.py): **29 flags instalados y cero en `FUTURE_MODULES`**. Que estén instalados no significa que estén activados, configurados o homologados con un proveedor real. Un flag ausente o apagado bloquea su función.

Son funciones base, **sin un flag independiente con ese nombre**: acceso local y sesiones, Planes, Objetivos, Tareas, Departamentos, Usuarios, Parámetros, Prioridades, Horizontes, Etapas, Transiciones, Auditoría, Seguridad, Branding, Custodia y configuración del almacenamiento/validador. No se debe buscar ni inventar un flag `plans`, `tasks`, `evidence` o `branding`.

#### A. Operación diaria esencial

| Flag real | Función y problema que resuelve |
| --- | --- |
| `subtasks` | Divide una tarea en partes realizables y permite registrar su terminación sin perder la tarea principal. |
| `due_date_requests` | Formaliza solicitudes y decisiones de cambio de compromiso; evita acuerdos informales sin historial. |
| `kanban` | Muestra trabajo por etapas y permite movimientos autorizados con requisitos, motivo y evidencia cuando corresponda. |
| `timeline` | Ordena visualmente los periodos y compromisos; facilita detectar carga y fechas sin moverlas por arrastre. |
| `calendar` | Permite consultar/calcultar fechas con el calendario configurado; no reprograma compromisos guardados. |
| `analytics` | Resume ejecución, avance y puntualidad dentro del alcance del rol; evita revisar todas las tareas una por una. |
| `evaluations` | Prepara y sella evaluaciones departamentales de periodos concluidos, conservando su fotografía original. |
| `exports` | Entrega consultas y evaluaciones permitidas en archivos acotados, sin truncar silenciosamente resultados grandes. |

#### B. Opcionales internos

| Flag real | Función y problema que resuelve |
| --- | --- |
| `comments` | Conversación ligada a objetivos o tareas, con respuestas, menciones y revisiones; evita perder el contexto en mensajes dispersos. |
| `dependencies` | Relaciona predecesoras y sucesoras; impide completar trabajo que depende de tareas aún pendientes. |
| `impediments` | Registra bloqueos, responsables, severidad y resolución; hace visible por qué el trabajo no puede continuar. |
| `tags` | Clasifica registros con etiquetas controladas sin duplicar la estructura organizacional. |
| `custom_fields` | Añade datos definidos por la organización, con tipos y restricciones; no permite ejecutar reglas arbitrarias. |
| `templates` | Reutiliza una estructura aprobada para crear trabajo nuevo, sin convertir ejemplos en datos precargados del cliente. |
| `recurrence` | Genera trabajo repetitivo mediante reglas y ejecuciones acotadas; requiere responsable y operación programada aprobados. |
| `search` | Busca dentro de recursos autorizados sin exponer información ajena mediante resultados o conteos. |
| `saved_views` | Conserva filtros personales, departamentales u organizacionales según permisos; evita repetir una consulta habitual. |
| `notifications` | Gestiona la bandeja y preferencias internas; el envío y procesamiento exigen reglas/ejecuciones, no solo encender el flag. |
| `imports` | Analiza CSV/XLSX, simula y confirma lotes con controles; evita capturas repetitivas sin introducir datos sin revisión. |
| `executive_reports` | Genera PDF/XLSX desde evaluaciones finales, sin recalcular la fotografía histórica. |
| `advanced_operations` | Presenta salud, solicitudes de respaldo/verificación y políticas de conservación; no incluye por sí solo un agente real de respaldo instalado. |

#### C. Integraciones y servicios externos

| Flag real | Función y condición externa |
| --- | --- |
| `integrations` | Habilita la administración de integraciones; no configura destinos, credenciales o permisos automáticamente. |
| `email_notifications` | Envía avisos por SMTP aprobado; requiere además integraciones, notificaciones, credenciales y TLS. |
| `corporate_messaging` | Envía avisos por conectores aprobados de Slack, Teams o Telegram; no es un chat libre ni un conector genérico a cualquier URL. |
| `calendar_feeds` | Publica una suscripción de calendario personal de solo lectura y revocable; no sincroniza modificaciones de vuelta a OCOTE. Requiere `calendar`. |
| `sso` | Acceso institucional OIDC/SAML/LDAP; exige proveedor aprobado, mapeos probados y acceso local de emergencia, no autoasigna administradores por correo. |
| `devops` | Vincula trabajo con GitHub/GitLab y recepción controlada de eventos; no autoriza Bitbucket ni una sincronización irrestricta. |
| `api_keys` | Autoriza cuentas de servicio mediante claves con acciones, redes, propietario y departamentos limitados; no reutiliza sesiones humanas. |
| `outgoing_webhooks` | Entrega avisos firmados a destinos aprobados, con reintentos y trazabilidad; no garantiza entrega exactamente una vez. |

El almacenamiento local, S3 compatible y Azure Blob son proveedores, no flags separados. Los validadores tipados son `windows_defender`, `clamav` y `structural_only`; tampoco son flags del catálogo. La selección de un módulo nunca sustituye Guardar, Probar y Activar el proveedor correspondiente.

### 1.3. Modalidades de entrega y responsabilidades

| Aspecto | Escritorio Local Offline | Servidor Web empresarial con PostgreSQL local | Servidor Web con PostgreSQL externo/nube |
| --- | --- | --- | --- |
| Entregable | `OCOTE-Setup.exe` nuevo, una vez completados los insumos y gates; hoy no se declara generado. | ZIP firmado, SIG, pública aprobada y CMD del canal Web, sujeto a las advertencias de este manual. | Los mismos archivos Web; la base y conectividad las prepara TI/DBA. |
| Uso | Icono OCOTE, Edge/Chrome en modo App y perfil propio. | Navegadores de usuarios contra un HTTPS institucional. | Igual; la API conecta a la base externa, no el navegador directamente. |
| Python en cliente | Incluido en el EXE previsto, CPython3.12 x64 con Tcl/Tk y dependencias offline. | Python3.12 en el servidor; el CMD exige `py -3.12`. Navegadores no necesitan Python. | Igual que Web local. |
| PostgreSQL | Portable firmado; el Wizard puede crear únicamente un cluster nuevo privado. | Portable propio aprobado o servicio PG18 preparado por TI, con supervisión definida. | PG18 compatible, `btree_gist`, roles separados, CA/hostname, red aprobada y endpoint directo para migración. |
| Internet | No se necesita para instalar el bundle aprobado ni usar funciones internas locales; las integraciones externas sí requieren red a sus destinos. | Depende de proveedores y de cómo TI prepare dependencias; el CMD actual usa pip sin modo offline. | Se necesita conectividad privada/aprobada con la base; no implica que la aplicación sea pública en Internet. |
| TLS | CA y servidor distintos; SAN `localhost`; confianza solo `CurrentUser` con consentimiento. | Certificado/DNS/proxy HTTPS de TI. Autofirmado local no es homologación empresarial. | TLS de navegador a API y, además, PG `verify-full` con CA y hostname. |
| Operación | Host dedicado a la sesión; no detener un servicio preexistente. | Cuenta Windows persistente y supervisor/Task Scheduler aprobados, no la sesión del desarrollador. | Igual; OCOTE no inicia ni detiene la base gestionada. |

**Hardware:** el repositorio no fija un mínimo homologado de CPU, RAM, disco o usuarios concurrentes. No se deben vender cifras inventadas. La entrega desktop objetivo es Windows x64, con espacio para runtime, versiones, datos PG, evidencias y respaldos; el servidor requiere dimensionamiento de CPU/memoria/almacenamiento y pruebas de capacidad según usuarios, volumen y retención. TI debe aprobar un Windows mantenido compatible con los binarios y un almacenamiento fiable. Otra plataforma o proveedor no se homologa por aceptar un host en un formulario.

**Software del puesto:** Edge o Chrome registrados para desktop; navegador actualizado con Web Locks y contexto HTTPS para las sesiones Web. Node/npm son herramientas de construcción, no requisito del usuario final del paquete de producción.

**A cargo de cliente/TI:** identidad Windows persistente y recuperación DPAPI, DNS/TLS empresarial/proxy, firewall/red/CA de PostgreSQL, licencias/procedencia de componentes, custodio titular y suplente, respaldo fuera del host y prueba de recuperación, SMTP/SSO/mensajería cuando se soliciten, agente de operaciones y tareas programadas aprobados. Los conectores no se instalan ni activan por encender un flag.

**Antivirus:** Windows Defender es el recomendado para Windows si está disponible y se prueba correctamente. ClamAV necesita un `clamd` local mantenido y firmas frescas. No se exige instalar ambos. Solo formato no es antivirus: requiere contrasena actual, motivo y aceptación auditada, y nunca es alternativa automática cuando falla un motor.

### 1.4. Distribución, licencias y custodia del proveedor

El paquete Web contiene `manifest.json`, `sbom.cdx.json`, frontend construido, backend distribuible, cadena de doce revisiones, lock Python, inventario del lock npm y soporte autorizado; PostgreSQL se agrega explícitamente con `--postgres-dir`. No contiene datos vivos, `.env`, `.venv` de desarrollo, `node_modules`, respaldos ni llaves privadas del emisor.

El SBOM Web es CycloneDX1.6 y deriva de los locks; incluye componentes runtime y build/dev, sin afirmar que todos se ejecuten en cliente. El bundle desktop agrega su propio SBOM de Python/Tcl/Tk/dependencias/archivos nativos y textos de licencia, mientras conserva el SBOM Web dentro del ZIP. **SBOM no equivale a licencia para redistribuir todo, auditoría sin vulnerabilidades, certificado antivirus ni aceptación del cliente.** Revisar avisos y obligaciones de cada tercero, incluidas fuentes, iconos, runtime y bibliotecas. No hay un modelo de precio o licencia comercial de OCOTE fijado por este código.

| Protección | Qué hace | Qué no hace |
| --- | --- | --- |
| Ed25519 interna | Firma la identidad del ZIP/manifest y permite verificar el artefacto con la pública aprobada por canal independiente. | No firma el EXE para Windows ni establece confianza si un atacante sustituye ZIP y pública a la vez. |
| SHA-256 | Comprueba igualdad del archivo contra una huella confiable; útil en transferencia y recepción. | Un hash pegado junto a un archivo no acredita al emisor. |
| Authenticode | Firma comercial de ejecutables Windows con identidad del editor; requiere certificado/proceso y sellado de tiempo aprobados. | No la genera Inno automáticamente ni garantiza eliminar todos los avisos de SmartScreen: también intervienen reputación y políticas del equipo. |

**Cliente Web recibe exactamente el conjunto externo de cuatro archivos** por versión: `ocote-<version>.zip`, `ocote-<version>.zip.sig`, `ocote-release-public.pem`, `ocote-cliente.cmd`. Por ejemplo, con versión `v1.2.0`: `ocote-v1.2.0.zip` y `ocote-v1.2.0.zip.sig`. La pública debe ratificarse por un canal distinto. Las limitaciones del CMD actual deben resolverse antes de ofrecer ese conjunto como instalación automatizada apta para cliente.

**Usuario desktop recibe `OCOTE-Setup.exe`**, más su huella SHA256 por canal confiable y la documentación/avisos legales acordados. El instalador incluye internamente ZIP, SIG, pública, bootstrap y runtime; no necesita entregar el CMD ni pedir nueve rutas manuales. Un EXE antiguo rc1 no equivale al nuevo instalador autosuficiente.

**Nunca se incorporan a una entrega ni se publican:** llave privada Ed25519 del proveedor, copias de su bóveda o base de desarrollo, sellos DPAPI de desarrollo/pruebas/captura administrativa, DSN, credenciales, CA privada, certificados de firma con clave privada, logs/perfiles completos ni contenido del cliente. El estado/respaldos del propio cliente se conservan en su custodia privada: no se confunden con archivos comerciales del release.

**No perder la firma futura:** conservar la privada Ed25519 y su pública/fingerprint en almacenamiento del proveedor con ACL y protección de volumen/identidad. El formato generado por `keygen` es PKCS8 sin passphrase interna; no tratarlo como un archivo ya cifrado. Aprobar copias cifradas fuera del equipo en medios/gestor y ubicaciones separados, custodio y suplente, clave de recuperación por otro canal y pruebas de recuperación controladas. “No sale en una entrega al cliente” no prohíbe un respaldo cifrado de custodia autorizado; sí prohíbe publicar o trasladar la privada en claro. No inventar un flag `--password` de firma: no existe. No reutilizar claves sintéticas de tests. Si se pierde o compromete la privada, la rotación y distribución de una nueva ancla requieren un procedimiento explícito; no se recupera la privada desde la pública.

---

## BLOQUE 2: EMPAQUETADO, RUTAS Y GENERACION DE ENTREGABLES

### 2.1. Mapa maestro de ubicaciones

Las rutas de desarrollo son las inspeccionadas en este equipo. `C:\OCOTE` es la convención del CMD externo, no una ruta universal del desktop nuevo. `<version>`, `<UUID>` y `<hash-manifest>` son marcadores que se sustituyen; no se escriben literalmente en comandos de Windows.

| Ubicación | Uso y condición |
| --- | --- |
| `C:\Users\XML0234\Documents\personal\productividad-app\ocoteApp` | Raíz operativa del código; no instalar allí un cliente ni guardar evidencia productiva. |
| `C:\Users\XML0234\Documents\personal\productividad-app` | Raíz Git real. |
| `C:\Users\XML0234\OCOTE-Releases\release.sh` | Wrapper externo de release; no forma parte del clon. |
| `C:\Users\XML0234\OCOTE-Releases\ocote-cliente.cmd` | Plantilla externa del canal Web, con limitaciones vigentes descritas abajo. |
| `C:\Users\XML0234\OCOTE-Releases\<version>\` | Salida de `release.sh`; exige directorio nuevo. |
| `%LOCALAPPDATA%\OCOTE\release-signing` | Directorio de firma que usa el wrapper por defecto; `OCOTE_SIGNING_DIR` permite otro directorio aprobado. No se lee su contenido secreto para este manual. |
| `backend\.venv\Scripts\python.exe` | Python del entorno de desarrollo/release, no runtime cliente redistribuible. |
| `dist\ocote-app\browser\` | Frontend de producción generado por Architect. |
| `dist\ocote-app\architect-result.json` | Recibo de build que genera `backend/tools/delivery_build.cjs`. |
| `database\postgres\{bin,lib,share}\` | Insumo portable de desarrollo/release; nunca incluir `database\data`. |
| `database\data\`, `database\logs\` | Cluster/logs de desarrollo; no tocar ni copiar como distribución cliente. |
| `C:\OCOTE-Inputs\python312-tk\`, `C:\OCOTE-Inputs\wheels-win312\` | Ejemplos elegidos para insumos aprobados; no se afirma que existan. |
| `C:\Users\XML0234\OCOTE-Releases\<version>\offline-payload\` | Staging desktop de ejemplo fuera de Git; el builder exige salida nueva. No reutilizar si contiene `failed.json`/`building.json`. |
| `desktop\dist\OCOTE-Setup.exe` | Salida por defecto de Inno; usar `/O` para ubicarla fuera de Git, como se muestra abajo. |
| `C:\OCOTE\app\` | Release del CMD Web actual; su Python esperado es `backend\.venv\Scripts\python.exe`. |
| `C:\OCOTE\state\` | Estado Web elegido por CMD; debe ser **inexistente antes de Setup**. No crearlo anticipadamente. |
| `C:\OCOTE\tls\{ca.crt,server.crt,server.key}` | TLS del ejemplo Web; TI debe prepararlo con permisos y confianza adecuados. No equiparar su generador actual con el bootstrap desktop nuevo. |
| `C:\OCOTE\logs\setup.log` | Log técnico del Setup iniciado por el CMD. |
| `C:\OCOTE\evidencia-upgrade\complete.json` | Ruta fija del recibo que busca `reabrir` en ese CMD. La carpeta de evidencia tiene que ser nueva antes de `upgrade`. |
| `C:\OCOTE\plantillas\operations\` | Plantillas generadas por `plantillas`, no tareas ya instaladas. |
| `%LOCALAPPDATA%\Programs\OCOTE Desktop\<DesktopVersion>\` | Instalación desktop por defecto de Inno, con `python`, `desktop`, `delivery`, manifiestos y SBOM. |
| `%LOCALAPPDATA%\OCOTE\desktop-config.json` | Configuración atómica desktop, sin credenciales de usuario o SQL. |
| `%LOCALAPPDATA%\OCOTE\desktop\launcher.log` | Log del lanzador. Mismo directorio para `instance.json` y `browser-profile`. No publicar estos archivos. |
| `%LOCALAPPDATA%\OCOTE\versions\<hash-manifest>\release\` | Aplicación extraída/verificada por bootstrap; su carpeta padre guarda `ready.json`. |
| `%LOCALAPPDATA%\OCOTE\desktop-installation\tls\` | CA pública, certificado de servidor y llave privada del servidor del desktop nuevo. La llave CA no se guarda. |
| `%LOCALAPPDATA%\OCOTE\desktop-installation\state\` | Estado nuevo/sellado del desktop; `desktop-runtime.log` se guarda dentro. No se usa un `setup.log` separado en ese host. |
| `%LOCALAPPDATA%\OCOTE\desktop-installation\bootstrap.json` | Recibo de preparación; `bootstrap.pending.json` señala preparación interrumpida. |
| `<state>\prepared.json`, `paired.json`, `installing.json`, `sealed.json`, `bootstrap.dpapi` | Marcas/estado real de Setup; presencia parcial no autoriza borrarlas o regenerarlas. |
| `<state>\postgres-data\` | Carpeta relativa predeterminada de datos para Local portable; se sella la elegida. No es `database\data` del desarrollador. |
| `%LOCALAPPDATA%\OCOTE\instances\<UUID>\evidence\{quarantine,objects}` | Evidencias privadas por instancia y usuario Windows del backend; se preparan en Setup y al guardar almacenamiento. |
| `%LOCALAPPDATA%\OCOTE\vault\<UUID>\master.dpapi` | Raíz sellada de bóveda del cliente, distinta de la privada Ed25519 del proveedor. Necesaria en el plan de recuperación. |
| `%LOCALAPPDATA%\OCOTE\f7-delivery-operator\administrator.dpapi` | Relevo administrativo temporal del driver de pruebas, no dato distribuible ni credencial runtime. |

No se inspeccionaron bases, secretos, certificados privados ni servicios para comprobar si esos estados existen hoy. Las rutas variables se verifican en la instalación real autorizada.

### 2.2. Preparar y firmar Web/Servidor

**Posición y terminal:** Git Bash dentro de `ocoteApp`:

```bash
cd /c/Users/XML0234/Documents/personal/productividad-app/ocoteApp
git branch --show-current
git status --short
```

Prerequisitos: código revisado en la rama aprobada, Git limpio en todo el repositorio, locks intactos/revisados, `.venv` y `node_modules` preparados, PostgreSQL portable aprobado si se incluye Local, llave privada/pública reales bajo custodia, copia revisada del CMD y versión/salida nuevas. No ejecutar release desde una rama pendiente de aceptación. **Este manual temporal sin seguimiento hace que `release.sh` rechace la liberación**: retirarlo a custodia documental fuera del repositorio en una operación posterior autorizada, sin hacer `git clean`, reset destructivo ni un commit automático del manual.

Wrapper real, solo para una futura liberación autorizada y limpia:

```bash
bash ~/OCOTE-Releases/release.sh v1.2.0
```

`v1.2.0` es un ejemplo: comprobar que la versión/tag y `~/OCOTE-Releases/v1.2.0` no existan y elegir otra si ya se usaron. El wrapper recibe solo `<version> [--tag]`; **no recibe `--postgres-dir`**. Incluye PostgreSQL desde `database/postgres` en su comando interno.

Secuencia real: Ruff, `pip check`, PG0, build Architect con `delivery_build.cjs`, package con PostgreSQL/SBOM, sign, verify-signature, copia de pública y CMD. No ejecuta la suite Angular completa: esa suite sigue siendo un gate aparte. No crea una publicación de GitHub ni sube assets. `--tag`, si se aprueba expresamente, crea tag anotado y ejecuta `git push origin <version>`; sin esa opción no etiqueta ni publica.

Equivalente directo del empaquetado/firma, desde la misma carpeta y con salida nueva ya elegida. Los nombres de privada/pública siguientes son los producidos por `keygen`; confirmar las rutas de la custodia real sin imprimir la privada:

```bash
OUT="$HOME/OCOTE-Releases/v1.2.0"
KEY_DIR="${OCOTE_SIGNING_DIR:-$LOCALAPPDATA/OCOTE/release-signing}"
mkdir "$OUT"
NG_CLI_ANALYTICS=false NG_BUILD_PARALLEL_TS=0 NG_BUILD_MAX_WORKERS=1 \
  node backend/tools/delivery_build.cjs
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery package \
  --build dist/ocote-app/browser --postgres-dir database/postgres \
  --output "$OUT/ocote-v1.2.0.zip"
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery sign \
  "$OUT/ocote-v1.2.0.zip" --private-key "$KEY_DIR/signing-private.pem" \
  --signature "$OUT/ocote-v1.2.0.zip.sig"
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery verify \
  "$OUT/ocote-v1.2.0.zip"
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery verify-signature \
  "$OUT/ocote-v1.2.0.zip" --public-key "$KEY_DIR/signing-public.pem" \
  --signature "$OUT/ocote-v1.2.0.zip.sig"
cp "$KEY_DIR/signing-public.pem" "$OUT/ocote-release-public.pem"
cp "$HOME/OCOTE-Releases/ocote-cliente.cmd" "$OUT/ocote-cliente.cmd"
```

No ejecutar el wrapper y este bloque sobre la misma salida. `verify` comprueba estructura/integridad; `verify-signature` agrega autenticidad contra la pública explícita. Si no se ofrece Local portable, el CLI directo permite omitir `--postgres-dir`; el wrapper actual no ofrece ese modo y el builder desktop sí exige portable incluido.

Primera creación de claves, **solo si se aprueba crear una autoridad nueva y no existe la custodia**:

```bash
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery keygen \
  --directory "$LOCALAPPDATA/OCOTE/release-signing"
```

No recrear claves para resolver que falta acceso a una privada existente. `keygen` exige carpeta nueva privada fuera de Git. La pública correspondiente debe ser aprobada y distribuida de forma independiente.

### 2.3. Preparar OCOTE-Setup.exe offline

**Antes de compilar:** falta en el estado documentado un runtime redistribuible limpio con inventario/huella/licencias aprobados, el wheelhouse completo y un ZIP nuevo firmado. Inno7 y `Spanish.isl` están disponibles. Python3.12.0 instalado en el equipo del desarrollador **no se adopta** como redistribuible por copiarlo.

Insumos obligatorios:

1. ZIP Web vigente firmado con cadena `20261130_0012`, portable PG y backend que contenga `Setup.prepare_evidence` de Punto1; SIG y pública aprobada. El builder comprueba esa capacidad. La capa desktop de Punto3 se copia por separado desde el código actual: no se afirma que `tools.delivery package` incluya `desktop/` dentro del ZIP Web. Para entregar el estado actual también debe incluirse la UI/nombres de Punto4 y la orientación de formularios.
2. CPython3.12 x64 portable completo con Tcl/Tk8.6: `python.exe`, `pythonw.exe`, `python312.dll`, `DLLs/_tkinter.pyd`, `DLLs/tcl86t.dll`, `DLLs/tk86t.dll`, `tcl/tcl8.6/init.tcl`, `tcl/tk8.6/tk.tcl`, bibliotecas y licencias reales. No una venv ni un embeddable sin Tk.
3. Inventario `format=ocote-python312-tk-v1`, `python_version`, `files` por ruta con `bytes`/`sha256`, `components` con `name`/`version`/`license_files`, incluyendo CPython/Tcl/Tk y dependencias nativas. SHA256 del inventario aprobado independientemente. Base sin paquetes ajenos en `Lib/site-packages`.
4. Wheelhouse compatible con todos los pins/hashes del `backend/requirements.lock` **incluido en el ZIP**; solo `.whl`, sin sdists, con licencias reales. El lock actual abarca también herramientas de pruebas/build: el builder no lo reduce silenciosamente.
5. Host release Windows x64/Python3.12 con dependencias de build disponibles e Inno Setup7 con `Languages\Spanish.isl`. Aprobar también redistribución, avisos legales y riesgos de seguridad.

**Desde `ocoteApp`, Git Bash**, usar una salida nueva. Sustituir `HUELLA_SHA256_APROBADA` por64 caracteres hexadecimales aprobados; no es un valor ejecutable de ejemplo:

```bash
backend/.venv/Scripts/python desktop/installer/prepare_payload.py \
  --artifact "C:/Users/XML0234/OCOTE-Releases/v1.2.0/ocote-v1.2.0.zip" \
  --signature "C:/Users/XML0234/OCOTE-Releases/v1.2.0/ocote-v1.2.0.zip.sig" \
  --public-key "C:/Users/XML0234/OCOTE-Releases/v1.2.0/ocote-release-public.pem" \
  --python-runtime "C:/OCOTE-Inputs/python312-tk" \
  --runtime-inventory "C:/OCOTE-Inputs/python312-inventory.json" \
  --runtime-inventory-sha256 HUELLA_SHA256_APROBADA \
  --wheelhouse "C:/OCOTE-Inputs/wheels-win312" \
  --output "C:/Users/XML0234/OCOTE-Releases/v1.2.0/offline-payload"
```

El builder verifica firma/ZIP antes de preparar dependencias, copia/verifica runtime, instala wheels offline con hashes, compara pins/licencias y ejecuta sonda de parche Python exacto/x64/Tcl/imports y `pip check`. Produce `python/`, `desktop/`, `delivery/{release.zip,release.zip.sig,public.pem}`, `runtime-inventory.json`, `sbom.cdx.json`, `offline-manifest.json` y `desktop/offline-anchor.sha256`. Un intento con `building.json` o `failed.json` no se distribuye ni reutiliza.

**Icono:** `desktop/assets/ocote.ico` ya es el insumo de la plantilla. No regenerarlo en cada liberación ni modificar logos oficiales. Si se aprueba comprobar una derivación, el script admite esta salida externa; generarla no cambia por sí sola el icono que consume Inno:

```bash
backend/.venv/Scripts/python desktop/installer/build_icon.py \
  --source public/logos/ocote-icon.png \
  --output "C:/Users/XML0234/OCOTE-Releases/v1.2.0/staging/ocote.ico"
```

**Compilación, desde `ocoteApp`, Git Bash**, únicamente con el payload aprobado y completo:

```bash
ISCC='C:/Users/XML0234/AppData/Local/Programs/Inno Setup 7/ISCC.exe'
MSYS_NO_PATHCONV=1 "$ISCC" \
  /DDesktopVersion=1.2.0 \
  '/DOfflinePayload=C:/Users/XML0234/OCOTE-Releases/v1.2.0/offline-payload' \
  '/OC:/Users/XML0234/OCOTE-Releases/v1.2.0' \
  desktop/installer/ocote-desktop.iss
```

Banderas `/D` vigentes de esta plantilla: **`DesktopVersion` y `OfflinePayload`**. `/O` es la opción de Inno para salida. No acepta las antiguas definiciones de ZIP/SIG/pública/CMD por separado. `Spanish.isl` se resuelve desde `compiler:Languages\Spanish.isl`. El instalador copia el payload, crea accesos del usuario y puede abrir OCOTE al terminar; no importa tareas, ejecuta CMD oculto ni migra una instalación existente por compilar.

Resultado del ejemplo: `C:\Users\XML0234\OCOTE-Releases\v1.2.0\OCOTE-Setup.exe`. Después del proceso Authenticode aprobado, calcular la huella del archivo **final ya firmado**, en Git Bash:

```bash
cd /c/Users/XML0234/OCOTE-Releases/v1.2.0
sha256sum OCOTE-Setup.exe > OCOTE-Setup.exe.sha256
sha256sum --check OCOTE-Setup.exe.sha256
```

La firma Authenticode modifica el EXE: no conservar como definitiva una huella calculada antes de firmarlo. En un cliente solo con `cmd`, sin PowerShell, `certutil -hashfile OCOTE-Setup.exe SHA256` permite comparar el hash con el recibido por canal confiable. No presenta por sí solo prueba de autenticidad.

### 2.4. Actualizar clientes sin perder datos

Una versión nueva `v1.x.y` significa build/paquete/firma/recibos nuevos; no renombrar un ZIP anterior. El código actual admite fuentes `20261126_0011` y `20261130_0012` hacia `20261130_0012`, con no-op si ya está aplicado. Eso no autoriza ejecutar código0012 contra un origen0011 sin el upgrade controlado.

Protocolo obligatorio: aprobar ventana y operador; verificar ancla/firma/compatibilidad; detener escritores propios mediante procedimiento aprobado; lock persistente/mantenimiento; respaldo cifrado y descifrado autenticado; restauración en base aislada; ensayo de migración/no-op allí; migración autorizada del destino real; integridad/ACL/permisos/bóveda/raíces/historia; recibo autenticado; desplegar aplicación/dependencias de la versión correspondiente conservando estado/TLS/evidencias; arrancar en mantenimiento; comprobar salud TLS e identidad; ejecutar `reopen`. Fallo conserva mantenimiento y evidencia, no autoriza rollback o restauración destructiva.

**La base de verificación tiene formato exacto `ocote_f2_restore_` más32 hexadecimales**, por ejemplo generado por `uuid.uuid4().hex`; nunca el origen ni el nombre sugerido `ocote_restore_check` del CMD. **`--evidence` debe señalar una carpeta que no exista**, y el marker `--maintenance` tampoco debe existir al iniciar un intento nuevo. No borrar intentos anteriores para conseguirlo.

**Limitaciones observadas del wrapper Web actual:**

- `instalar` extrae e instala con pip antes de verificar firma, crea `STATE_DIR` antes de llamar a un Setup que rechaza cualquier directorio de estado existente, y su TLS automático reutiliza un único certificado CA/servidor sin el proceso privado del desktop.
- `actualizar` ejecuta desde la instalación ya existente, crea `EVIDENCE_DIR` antes del CLI que exige carpeta nueva y propone un nombre de restore que no cumple el patrón. No incluye una fase explícita de desplegar el frontend/backend nuevo; un mensaje de upgrade de BD no acredita actualización de archivos.
- `reabrir` busca un recibo fijo y usa el runtime/artefacto configurados: requiere correspondencia verificada de código, ancla, instancia y CA; no basta con arrancar cualquier API.

**Por ello no se debe usar esta copia del wrapper como instalador/actualizador homologado en cliente hasta corregirla y probarla bajo otra autorización.** Este manual no la modifica ni propone saltarse sus cercos. Tampoco asegura que un verificador viejo acepte un target nuevo: verificar la versión del código que ejecutará la actualización.

El CLI directo de `tools.delivery upgrade` sí declara estas banderas actuales, para que un operador prepare un runbook autorizado. Ejecutarlo desde el **release firmado compatible elegido**, con su Python y `PYTHONPATH=backend`, nunca desde un checkout de desarrollo contra un cliente. Plantilla de sintaxis para Git Bash; todos los marcadores `__...__` requieren datos aprobados, y `__EVIDENCIA_NUEVA__` no debe existir:

```bash
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery upgrade \
  --artifact "__ZIP_NUEVO__" --signature "__SIG_NUEVA__" --public-key "__ANCLA_APROBADA__" \
  --pg-bin "__BINARIOS_PG18_APROBADOS__" \
  --evidence "__EVIDENCIA_NUEVA__" --maintenance "__STATE__/maintenance.json" \
  --trusted-sha256 __SHA256_VERIFICADO__ --restore-database __ocote_f2_restore_MAS_32_HEX__ \
  --operator "__OPERADOR_REAL__" --writers-stopped --execute
```

El proceso pide por entrada interactiva modalidad/host/IP/puerto y credenciales runtime/migrador con `getpass`; gestionado usa `verify-full`/CA. No hay flag `--admin-password`, `--state` de upgrade ni permiso implícito para inventar un operador. `--writers-stopped` es una confirmación humana, no detiene la API por sí mismo. `--pg-bin` solo puede omitirse si el arbol portable firmado cumple las comprobaciones del CLI.

Después de un upgrade realmente verificado y de arrancar la API correcta en mantenimiento:

```bash
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery reopen \
  --state "__STATE__" --receipt "__EVIDENCIA__/complete.json" \
  --maintenance "__STATE__/maintenance.json" --ca-file "__TLS__/ca.crt" \
  --artifact "__ZIP_NUEVO__" --signature "__SIG_NUEVA__" --public-key "__ANCLA_APROBADA__" \
  --expected-instance __UUID_REAL_DE_INSTANCIA__ --origin __ORIGEN_HTTPS_SELLADO__ \
  --operator "__OPERADOR_REAL__" --execute
```

`reopen` no migra ni sustituye un respaldo: valida recibo autenticado, instancia, marker, artefacto y salud/identidad TLS antes de archivar el mantenimiento. El desktop existente también conserva `desktop-config.json`: instalar otro EXE no actualiza mágicamente sus rutas ni la base; aplicar el protocolo y revisar rutas bajo control de cambios.

---

## BLOQUE 3: INSTALACION, CONFIGURACION Y USO

### 3.1. Escritorio: recorrido de una instalación nueva

Esta es la conducta implementada prevista para el nuevo EXE, aún pendiente de validación en PC limpia:

1. Recibir el EXE aprobado y su hash, comprobar editor/firma y procedencia por canal confiable. No instalar el rc1 antiguo como si incluyera el nuevo bootstrap offline.
2. Ejecutar por doble clic `OCOTE-Setup.exe`. El asistente de Inno está en español y utiliza privilegios del usuario. Python/Tk/dependencias ya van incluidos; Edge/Chrome sigue siendo requisito.
3. Abrir **OCOTE**. El bootstrap comprueba el inventario del runtime y la firma Ed25519 del ZIP antes de habilitar `site` e importar/extraer la aplicación. La raíz de confianza sigue siendo el instalador/interprete/verificador aprobados; el hash adyacente no se autofirma.
4. Preparar TLS privado y las nueve rutas automáticas. La CA es distinta del servidor; se verifica vigencia, llave y SAN `localhost`. No hay regeneración silenciosa ante un TLS parcial o expirado.
5. Responder al consentimiento de instalar `ca.crt` en **ROOT/CurrentUser**. Rechazar no instala confianza ni baja TLS; el navegador puede bloquear hasta que se apruebe la confianza. No se usa LocalMachine automáticamente. Existe el acceso **Confiar CA local de OCOTE** para volver a solicitar consentimiento.
6. Si el estado no existe, OCOTE muestra `/instalacion` en su misma ventana App y presenta localmente el código temporal de15min. Introducirlo en el Wizard; no enviarlo por chat ni pegarlo en una URL. La carpeta de evidencias se prepara usando el UUID real que asigna Setup, no una identidad ficticia del instalador.
7. Elegir Local o Servidor externo. Local propone puerto5432, carpeta relativa `postgres-data`, base fija `ocoteAppDatabase` y tres contrasenas distintas fuertes para postgres/migrador/runtime. Externo requiere datos y roles del DBA/CA `verify-full`. El puerto HTTPS8443 no es el puerto PG.
8. Validar o probar; capturar nombre/correo/contrasena/confirmación del primer Administrador, zona horaria oficial y motivo; revisar y confirmar el destino nuevo y sellado. No se precargan personas, catálogos ni configuración de negocio.
9. Tras sellar, el dispatch existente activa el runtime y el navegador continúa a `/login` en la misma ventana. En posteriores aperturas un estado sellado va directo al runtime. Estado parcial, mantenimiento, `local-failure.json` o bootstrap interrumpido bloquean para recuperación; no borrar carpetas para que parezca nuevo.
10. Al cerrar, esperar **“Cerrando OCOTE y deteniendo servicios...”**. Se detienen cooperativamente solo los procesos propios verificados; un runtime o cluster preexistente y Remote no se poseen ni se apagan. Una reapertura rápida espera por IPC y no crea otra API.

**Configurar OCOTE (avanzado)** es opcional, no un requisito de captura de nueve rutas. El perfil del navegador es exclusivo; no usar el perfil personal ni eludir advertencias TLS con flags de navegador.

### 3.2. Web/Servidor: recepción y comandos existentes

El operador prepara carpeta de recepción con **un solo ZIP de la versión**, su SIG, pública aprobada y CMD. El CMD localiza `ocote-*.zip` junto a sí mismo; no mezclar varias versiones porque no ofrece un selector inequívoco.

Ejemplo de posición, **cmd**, desde la carpeta de recepción:

```bat
cd /d C:\OCOTE\entregas\v1.2.0
ocote-cliente.cmd instalar
```

**No ejecutar hoy ese ejemplo en cliente:** es la sintaxis real, pero la copia inspeccionada tiene los bloqueos descritos en2.4. Debe corregirse/homologarse antes de convertirlo en paso operativo. No se corrige borrando `state`, aceptando TLS inseguro o verificando después de instalar código no autenticado.

Los otros subcomandos existen y se invocan desde la misma carpeta, cada uno en su momento y con permisos propios:

```bat
ocote-cliente.cmd plantillas
ocote-cliente.cmd actualizar
ocote-cliente.cmd reabrir
```

No es un bloque para ejecutar consecutivamente. `plantillas` genera archivos, no importa tareas; `actualizar` exige ventana de mantenimiento/escritores detenidos y también está bloqueado por las incompatibilidades del wrapper; `reabrir` solo corresponde después de upgrade, despliegue y salud verificados. El CMD no ofrece subcomando `iniciar`: el runtime se inicia mediante el CLI o supervisor aprobado.

Para un runbook Web preparado por TI, la interfaz directa de Setup, desde la raíz de un release ya verificado y con `.venv` preparada, es:

```bat
set "PYTHONPATH=C:\OCOTE\app\backend"
C:\OCOTE\app\backend\.venv\Scripts\python.exe -m tools.delivery setup ^
  --state "C:\OCOTE\state" --port 8443 --origin "https://localhost:8443" ^
  --tls-cert "C:\OCOTE\tls\server.crt" --tls-key "C:\OCOTE\tls\server.key" ^
  --log-file "C:\OCOTE\logs\setup.log" ^
  --artifact "C:\OCOTE\entregas\v1.2.0\ocote-v1.2.0.zip" ^
  --signature "C:\OCOTE\entregas\v1.2.0\ocote-v1.2.0.zip.sig" ^
  --public-key "C:\OCOTE\entregas\v1.2.0\ocote-release-public.pem"
```

Precondiciones: TLS y logs privados preparados por TI; **`C:\OCOTE\state` aún no existe**; sin `.env`/`.local` heredados en el paquete ni `DATABASE_URL`/`PGPASSWORD` de desarrollo heredados; firma verificada antes de extraer/instalar dependencias por un bootstrap confiable; identidad Windows aprobada. No es un procedimiento de reset ni una solución para el origen del desarrollador. Abrir `https://localhost:8443/instalacion`, no solo la raíz; el código de un uso se muestra en la consola local del Setup Web y no debe registrarse/compartirse como log de soporte.

Runtime sellado, con las mismas rutas de firma/TLS y sin `--origin`:

```bat
C:\OCOTE\app\backend\.venv\Scripts\python.exe -m tools.delivery runtime ^
  --state "C:\OCOTE\state" --port 8443 ^
  --tls-cert "C:\OCOTE\tls\server.crt" --tls-key "C:\OCOTE\tls\server.key" ^
  --log-file "C:\OCOTE\logs\api.log" ^
  --artifact "C:\OCOTE\entregas\v1.2.0\ocote-v1.2.0.zip" ^
  --signature "C:\OCOTE\entregas\v1.2.0\ocote-v1.2.0.zip.sig" ^
  --public-key "C:\OCOTE\entregas\v1.2.0\ocote-release-public.pem"
```

**Proxy empresarial:** TI puede publicar, por ejemplo, `https://ocote.empresa.example` en443 y dejar el proceso solo en `127.0.0.1:8000`. En el CLI elegir `--port 8000 --behind-approved-proxy` en lugar de `--tls-cert/--tls-key`; en Setup, `--origin https://ocote.empresa.example`. El proxy debe estar aprobado, conservar el origen/HTTPS y no registrar secretos. El flag no configura proxy, DNS ni confianza. No cambiar solo `BEHIND_PROXY=1` en el CMD y dejar sus valoreslocalhost/8443 para una instalación empresarial real; requiere runbook y prueba propios. Nunca publicar el upstream HTTP ni la base PG directamente a los usuarios.

### 3.3. Posinstalación obligatoria, en orden

La instalación crea la base/primer Administrador y el sellado; **no equivale a “Configuración completa” del negocio**. Iniciar sesión con ese Administrador, no usarlo como identidad cotidiana si hay un rol apropiado.

1. **Seguridad:** en Configuración institucional, configurar política de acceso, sesiones, intentos/bloqueo y límites. No copiar números sin una decisión del responsable. Entre otros, longitud mínima12..64, contrasena máxima128, tamaños de página subconjunto5/10/20/50 que conserva5; la UI valida los demás rangos. La reautenticación pide la contrasena actual y queda auditada.
2. **Parámetros:** registrar `organization_name`, `organization_timezone`, `evidence_max_bytes` y `export_max_rows`. La zona oficial acordada usa un identificador como `America/Mexico_City`; es decisión de bootstrap, no una variable para cambiar por viaje. Se bloquea desde la primera tarea/evaluación. Límites actuales de esos parámetros: evidencia1..10485760 bytes y exportación1..10000 filas. No habilitar tamaños ilimitados.
3. **Prioridades/Horizontes/Etapas/Transiciones:** mantener prioridad `normal` activa; registrar los cinco códigos de horizonte `annual`, `semiannual`, `quarterly`, `monthly`, `custom`, con `custom` activo. Crear una etapa inicial abierta activa sin requisitos, una terminal completada activa y caminos desde todas las etapas activas a la terminal. Posiciones únicas, transiciones sin autoenlace/salida de terminal y roles válidos; las activas incluyen Administrador y no Gerente. Recargar Configuración hasta que reporte **Configuración completa**. No basta con crear etapas sin sus transiciones.
4. **Módulos, Branding, Calendarios:** activar explícitamente lo que se usará, no todo el catálogo. Configurar nombre/textos/logo/colores con contraste mínimo4.5:1; la previsualización no publica hasta guardar. Definir días laborales, alcance/herencia y festivos si se usará cómputo laboral; guardar calendarios no mueve fechas existentes.
5. **Salud y custodia:** registrar titular y suplente independientes y contactos reales; no inventar un suplente ni confundir contacto completo con recuperación probada. En Proveedores, guardar el almacenamiento privado local con la ruta administrativa propuesta, probarlo y activarlo. Después elegir Windows Defender, guardar un `timeout` entero1..120 segundos, probar y activar. ClamAV, si se elige, usa puerto1..65535 y timeout1..8; no se introduce una ruta libre de ejecutable. Cada cambio invalida prueba/activación y la prueba debe corresponder a la misma revisión con vigencia de10min. Solo un validador activo. Probar no activa. Solo formato exige confirmación de contrasena, motivo10..1000 y aceptación explícita auditada; no protege contra malware.
6. **Departamentos y Usuarios:** crear departamentos, cuentas individuales y roles; Líder/Colaborador requieren departamento. No se degrada el último Administrador activo ni se desactiva/reasigna sin resolver las dependencias de trabajo abiertas.
7. **Primer trabajo:** crear un Plan borrador con periodo y un Objetivo del departamento dentro de ese periodo; activar el Plan antes de crear tareas operativas. Crear la Tarea con persona responsable, prioridad y fechas contenidas. No sembrar ejemplos ni crear personas ficticias en la instalación cliente. Para evidencias, comprobar proveedor/validador y permisos reales antes de adjuntar archivos autorizados.

#### Qué activar al inicio

| Decisión inicial sugerida, no automática | Flags y condiciones |
| --- | --- |
| Flujo operativo habitual | `subtasks`, `due_date_requests`, `kanban`, `timeline`, con catálogo/grafo completos. |
| Consulta gerencial cuando se vaya a utilizar | `analytics`, `evaluations`, `exports`; no conceden acceso al Colaborador y requieren datos/periodos válidos. |
| Calendario acordado | `calendar`, después de configurar días/festivos; no confundirlo con feeds externos. |
| Colaboración gradual | `comments`, `search`, `saved_views`, `tags`; activar solo si la organización los utilizará y define sus reglas. |
| Extensiones que necesitan preparación funcional | Mantener inicialmente apagados `dependencies`, `impediments`, `custom_fields`, `templates`, `recurrence` hasta acordar responsables, reglas y, para recurrencia, ejecuciones aprobadas. |
| Archivos masivos/reportes | `imports`, `executive_reports` solo tras validar archivos/proveedores, permisos y flujo de simulación/fotos finales. |
| Avisos internos | `notifications` cuando haya reglas, preferencias y procesamiento aprobados; no promete envíos por sí solo. |
| Servicios externos, apagados hasta tener proveedor real | `integrations`, `email_notifications`, `corporate_messaging`, `calendar_feeds`, `sso`, `devops`, `api_keys`, `outgoing_webhooks`. Para correo/mensajería, además `notifications`; para feeds, además `calendar`. |
| Operaciones supervisadas | `advanced_operations` solo con responsable, destino, cuenta de servicio y agente de backup/restore aprobado; la pantalla no instala el agente. |

La recomendación es una elección operativa inicial, no un nuevo default en BD ni una dependencia formal inventada. Cada función comprueba además sus permisos, flags y configuración en servidor. El almacenamiento/evidencias no aparece como un flag independiente que haya que encender.

### 3.4. Operación diaria y roles

**Planes → Objetivos → Tareas/Subtareas:** planear resultados y periodos reales, asignar responsables y compromisos. **Evidencias → Kanban:** adjuntar archivos de la misma tarea; mover por transiciones permitidas y requisitos. **Timeline:** consultar periodo/fechas originales y vigentes, no reprogramar por arrastre. **Solicitudes de fecha:** justificar un cambio y esperar la decisión de alguien con facultades, distinto de quien lo solicita al aprobar. **Analítica/Evaluaciones:** revisar el corte permitido y finalizar solo un periodo concluido con datos y resumen; una foto final no se recalcula por cambios posteriores.

| Facultad resumida | `admin` | `gerente` | `lider` | `colaborador` |
| --- | --- | --- | --- | --- |
| Configuración, personas, proveedores | Global, excepcional y auditada | No | No | No |
| Crear/gestionar planes y objetivos | Global | Global | Consulta dentro de su alcance | Solo contexto mínimo en sus tareas |
| Crear/reasignar/programar tareas y gestionar subtareas | Global | Consulta global | Su departamento | No crea ni reasigna |
| Mover etapa y adjuntar evidencia | Global | Solo consulta | Su departamento | Solo sus tareas asignadas |
| Completar subtarea existente | Global | Solo consulta | Su departamento | Solo sus tareas asignadas |
| Solicitar/cancelar cambio de compromiso | Global | Global | Solicita en su departamento y cancela las propias pendientes | No |
| Aprobar/rechazar/cambiar compromiso | Global | Global | No | No |
| Kanban/Timeline/historial | Global | Global | Su departamento | Solo asignadas, sin totales de otros |
| Analítica/exportación | Global | Global | Su departamento | No |
| Crear/finalizar evaluaciones | Global | Global | Solo consulta de finales propias | No |

Las capacidades empresariales siguen además módulo/alcance y responsabilidad; no se deducen del botón visible. Un UUID conocido no concede acceso. API devuelve404 para un recurso ajeno/inexistente y403 para una acción prohibida sobre un recurso visible. Los nombres legibles nuevos son de presentación: UUIDs, enums y versiones permanecen como referencias de API/estado, con detalles secundarios para soporte.

### 3.5. Respaldo y soporte

Respaldar coordinadamente: BD, evidencias/objetos y sus hashes, copias cifradas con metadatos/DEK envuelta, estado sellado/identidad y material de recuperación autorizado de la raíz, configuración TLS/llave privada del servidor bajo custodia, artefacto firmado y pública aprobada, configuración de supervisor y recibos. Mantener copia fuera del host y custodios independientes. No copiar `database/data` en vivo como si fuera un backup PostgreSQL consistente.

Un dump aislado no garantiza recuperar bóveda/evidencias. Una copia `master.dpapi` o `bootstrap.dpapi` no es portable por sí sola a otra identidad/equipo: DPAPI requiere un procedimiento de recuperación/re-sellado aprobado y ensayado. No distribuir material de otro cliente o del desarrollador para resolverlo. La retención no autoriza purgar historia de negocio.

Objetivos históricos D06: RPO≤24h/RTO≤4h, **no SLA**. Medirlos con un restore real aislado y comprobar BD+objetos+permisos+descifrado+salud/negativos. Una tarea diaria o un hash no prueban recuperación. El agente de backup/restore y custodia off-host reales siguen pendientes de homologación.

| Caso | Qué revisar y qué no hacer |
| --- | --- |
| Cierre seguro pendiente de PostgreSQL | Revisar `launcher.log` y `<state>\desktop-runtime.log`; esperar/reintentar el cierre explícito. Se verifica propiedad PID/instante/directorio/puerto/imagen antes de `pg_ctl ... -m fast -w`. Nunca forzar PG, terminar procesos ajenos ni borrar `postmaster.pid` manualmente. Un residual requiere diagnóstico y autorización específica. |
| `409` | Conflicto de versión/estado/regla. Conservar datos del formulario; descartar y recargar explícitamente antes de reenviar. No sobreescribir ni hacer retry automático. |
| `503` | Servicio, configuración, raíz, validador o dependencia no disponibles; no es prueba de destino nuevo. Revisar configuración y log privado con responsable. No bajar permisos ni cambiar a modo sin antivirus automáticamente. |
| `PROVIDER_UNAVAILABLE_OR_UNSAFE` | Revisar proveedor aprobado, host/IP, CA/hostname/vigencia, permiso de destino privado, conectividad y prueba de la revisión. No permitir redirects/HTTP/cualquier IP ni sustituir el error por éxito. |
| Certificado no confiable/expirado/SAN distinto | Comprobar origen exacto y CA/llave/cadena/vigencia con TI. Desktop solicita solo CurrentUser y consentimiento. No desactivar validación ni bajar Secure; TLS parcial/expirado no se regenera silenciosamente. |
| Archivos no disponibles | Verificar carpeta privada, permisos, mismo usuario Windows, Guardar → Probar → Activar y validador activo; después permisos/estado de la tarea. No publicar la carpeta ni mover objetos sin procedimiento. |
| Estado parcial o mantenimiento | Conservar estado/markers/recibos y pedir recuperación. No borrar `state`, regenerar claves, repetir Setup ni quitar manualmente maintenance. |
| Setup Web no abre | Revisar `C:\OCOTE\logs\setup.log`, TLS y el rechazo de estado preexistente; aplicar las advertencias del CMD. No es un motivo para borrar datos. |
| “Configuración incompleta” | Revisar los cuatro parámetros, los cinco horizontes, prioridad normal y caminos del grafo a terminal; recargar el diagnóstico. No inventar transiciones ni cambiar grants. |

Compartir solo código seguro, referencia de solicitud/instancia y un extracto saneado por canal aprobado. No enviar perfiles, cookies, tokens, contrasenas, claves, DSN, cuerpos completos ni logs privados sin revisión. El código de emparejamiento no es dato de soporte para copiar a chats.

---

## BLOQUE 4: CONTINUIDAD TECNICA Y RELEVO

### 4.1. Retomar en otra máquina

Requisitos: Git y Git Bash, CPython3.12 para herramientas, Node/npm compatibles con Angular21, Chrome para tests, PostgreSQL18 Windows con bin/lib/share aprobados y cluster nuevo autorizado cuando corresponda; Inno7/Spanish para desktop. Referencia de entorno documentada: Node22.21.1/npm10.9.4. Lock inspeccionado: Angular core21.2.26, CLI21.2.31, TypeScript5.9.3. Los rangos de `package.json` no sustituyen los pins reales del lock. El Python redistribuible desktop es un insumo distinto del Python de desarrollo.

No clonar una `.venv`, `node_modules`, cluster activo, `.env` o DPAPI ajeno como método de instalación. El clon no incluye automáticamente los wrappers externos, claves de firma ni sus permisos. Obtener el URL/canal del repositorio autorizado; no inventar uno.

Desde la raíz `ocoteApp`, Git Bash, en un clon nuevo y después de revisar los locks:

```bash
git branch --show-current
git status --short
py -3.12 -m venv backend/.venv
backend/.venv/Scripts/python -m pip install --require-hashes -r backend/requirements.lock
backend/.venv/Scripts/python -m pip check
npm ci
```

Crear `.venv` solo si no existe; no sobrescribir un entorno vigente sin decidirlo. No regenerar locks ni usar `npm update`/`pip install -U` para resolver un conflicto. En otro SO cambian rutas/binaries y se requiere validación propia, no una promesa de portabilidad por cambiar `/Scripts` por `/bin`.

Preparar configuración local privada con el operador, no copiando ni mostrando secretos del otro host. `app_env`, conexión `ocote_runtime`, claves auth y origen deben corresponder al entorno. El helper no carga `.env` ni actualiza Alembic. Antes de una operación backend/PG autorizada, no por una tarea documental:

```bash
bash scripts/init-dev.sh --check
```

Si PG está detenido y se autoriza arrancarlo/configurar un clon nuevo:

```bash
bash scripts/init-dev.sh
bash scripts/init-dev.sh --check
```

Esos comandos pueden conectar, iniciar y crear la base de desarrollo si corresponde; no son verificaciones documentales. No ejecutarlos contra cliente/nube, sin cluster aprobado, ni después de un error como si ese error autorizara `initdb`, reset o retirar un PID. El nombre es exactamente `ocoteAppDatabase`. El fallback público del helper solo es de desarrollo y jamás una credencial cliente.

**Servidor backend local**, solo si no existe otro proceso y hay autorización/configuración compatible:

```bash
env -u PGPASSWORD backend/.venv/Scripts/python -m uvicorn app.main:create_app \
  --factory --app-dir backend --host 127.0.0.1 --port 8000 --no-access-log
```

**Otra terminal Git Bash en `ocoteApp`, frontend local**:

```bash
npm start -- --host 127.0.0.1 --port 8443 --ssl --no-open
```

Abrir `https://localhost:8443/login`; no `http://localhost:4200` ni `https://127.0.0.1:8443`. Proxy `/api` apunta a `127.0.0.1:8000` sin cambiar el origen. No cambiar `AUTH_ORIGIN` o bajar cookies Secure para sortear TLS. Un origen de código0012 no está listo contra una base0011: necesita un upgrade aprobado, no un arranque que lo oculte. No recrear el primer Administrador ni auth de una instalación que ya los tenga.

### 4.2. Arquitectura y mapa del código

| Ruta | Responsabilidad |
| --- | --- |
| `src/app/auth`, `src/app/core`, `src/app/shared` | Sesión/Wizard, acceso HTTP y presentación común; notas y ayuda de formularios, diccionarios y detalles seguros. |
| `src/app/admin`, `src/app/operations` | Administración y trabajo cotidiano Angular standalone/lazy/Material. |
| `src/styles.scss`, `src/_ocote-tokens.scss`, `src/_ocote-palettes.scss` | Sistema visual OCOTE, tipografía local, foco/contraste y tema Material. |
| `backend/app/routers`, `services`, `models`, `schemas`, `core` | HTTP/autorización, reglas, persistencia, contratos tipados y seguridad. |
| `backend/app/services/read_labels.py` | Nombres aditivos de lectura ya autorizada, no un directorio público ni sustituto de IDs al mutar. |
| `backend/alembic/versions` | Cadena de doce revisiones, no editar las ya publicadas. |
| `backend/tools/delivery*.py`, `delivery_build.cjs` | Artefacto firmado, bootstrap/runtime/update/reopen/SBOM/build y soporte de release; no todos se distribuyen. |
| `backend/tools/f1_local.py` a helpers F12 | Herramientas históricas de ensayos/releases concretos, no actualizadores genéricos cliente. |
| `desktop/` | Bootstrap confiable, lanzador/host, scripts de build e Inno, sin fork del frontend/backend. |
| `scripts/` | Helpers locales Bash y sus pruebas con dobles. |
| `docs/` y `AGENTS.md` | Contratos y evidencia; las actas antiguas conservan su contexto, no sustituyen el estado reciente. |

Stack actual: Angular21/Material/CDK, SCSS, Source Sans3 e iconos locales, ECharts y vis-timeline; FastAPI/Pydanticv2/SQLAlchemy2/psycopg3/Alembic/Python3.12; PostgreSQL18. `pyproject.toml` define dependencias/rangos y el lock fija versiones/hashes. Node no se ejecuta en el cliente de producción.

Autenticación: JWT RS256 y token CSRF solo en memoria de Angular; refresh en cookie HttpOnly/Secure, no JSON/localStorage. Web Locks más coordinación entre pestañas; sin coordinación falla cerrado. Un401 permite un reintento de sesión controlado; otro401 limpia identidad. Origin/Referer los genera el navegador, no se falsifican. Autorización en servidor por rol **y** alcance antes de consultar/paginar/agregar.

Bóveda AES-256-GCM: secretos write-only, nonce/AAD y versiones controlados; GET no devuelve plaintext/ciphertext/DEK/raíz. Raíz sellada en Windows mediante DPAPI y ligada a identidad de instancia; firma Ed25519 de release es otra clave y otro propósito. Cuenta SQL `ocote_runtime` para operación; `ocote_migrador` para migraciones autorizadas, jamás el superusuario en runtime. Nube usa `verify-full` y CA/hostname verificados; migración/lock por endpoint directo.

### 4.3. Reglas que el relevo no debe romper

1. **Fail-closed:** fallo de permiso, configuración, certificado, antivirus, secreto, versión o identidad no activa un fallback permisivo ni convierte una base caída en virgen.
2. **Cero semillas de negocio automáticas:** no usuarios/demo/admin, catálogos, calendarios, flags o proveedores inventados. Las decisiones operativas se capturan explícitamente.
3. **Historia inmutable:** conservar `original_due_date`, `task_history`, `audit_events`, decisiones terminales, cierres y fotos finales. No cambiar fechas de hijos en cascada ni reabrir trabajo cerrado para ocultar un error.
4. **Comandos y permisos:** códigos/enums/UUID son referencias estables. Las etiquetas españolas no se envían en su lugar. `expected_version`, reason y alcance se validan en servidor;409 conserva/bloquea hasta descarte y recarga.
5. **Migraciones:** no `create_all`, DDL manual, `stamp head`, truncado o edición de revisiones publicadas. Nueva revisión aditiva, expand/backfill/validate/contract y segunda aplicación no-op comprobada. Fallo conserva mantenimiento y evidencia; preferir fix-forward autorizado, no restore destructivo.
6. **Archivos protegidos:** respetar los límites vigentes de AGENTS para revisiones0001-0012, helpers históricos, `scripts/`, logos y locks; otra autorización es necesaria para cambiarlos. No copiar data/binarios/secretos al Git, ni usar `git reset --hard`/checkout destructivo para limpiar cambios de otro.
7. **Windows:** no introducir `powershell.exe` en scripts/herramientas para sortear la política. Usar APIs Win32 permitidas y permisos privados desde creación. No cambiar ACL de carpetas ajenas ni crear amplio y luego fingir privacidad.
8. **Secretos:** no imprimir contrasenas, `PGPASSWORD`, entorno completo, tokens, DSN o llaves; no pedirlos por chat. Un proceso supervisor autorizado puede pasarlos en memoria/entorno temporal a un hijo y revocarlos después, nunca guardarlos en XML/CLI/logs.
9. **PostgreSQL propio:** cierre cooperativo con comprobación PID/instante/directorio/puerto/imagen y `pg_ctl fast/wait`; nunca forzar PG, borrar su PID o detener un cluster preexistente. La ausencia de una ventana no demuestra que PG haya terminado.
10. **Entrega:** misma aplicación y cadena de confianza para Web/desktop; no CMD oculto, runtime de desarrollo adoptado como portable ni EXE publicado por tener tests verdes. No renovar excepciones por documentar o cambiar de fase.

### 4.4. Pruebas y gates: comandos vigentes

Todos los comandos de este apartado se documentan **desde `ocoteApp`, Git Bash**, pero **no se ejecutaron para crear el manual**.

PG0, sin habilitar pruebas PostgreSQL reales:

```bash
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=0 PYTHONPATH=backend \
  backend/.venv/Scripts/python -m pytest -q --tb=short -rN backend/tests
backend/.venv/Scripts/python -m ruff check backend
backend/.venv/Scripts/python -m ruff check --config backend/pyproject.toml desktop
backend/.venv/Scripts/python -m pip check
```

PG0 usa dobles/temporales y omite los casos PG opt-in; no demuestra constraints PostgreSQL, antivirus, red/proveedores o instalación cliente reales. Sus pruebas pueden generar archivos temporales y deben ejecutarse solo cuando ese gate esté autorizado, no en esta tarea documental.

Suite Angular y producción:

```bash
CHROME_BIN='C:/Program Files/Google/Chrome/Application/chrome.exe' NG_CLI_ANALYTICS=false \
  npm test -- --watch=false --browsers=ChromeHeadless --progress=false --reporters=dots
NG_CLI_ANALYTICS=false NG_BUILD_PARALLEL_TS=0 NG_BUILD_MAX_WORKERS=1 \
  node backend/tools/delivery_build.cjs
git diff --check
```

El segundo comando usa exactamente el target `ocoteApp:build:production` mediante Architect, comprueba `result.success`, conserva typecheck/presupuestos, detiene el build y escribe `dist/ocote-app/architect-result.json`. `npm run build` también existe (`ng build`), pero hubo ejecuciones que generaron archivos y no terminaron: no contar una cancelación como éxito, ni quitar budgets o procesos ajenos para ocultarlo.

Pruebas estáticas/dobles del helper, solo en una operación de calidad autorizada:

```bash
bash -n scripts/init-dev.sh
bash -n scripts/db-start.sh
node --test scripts/db-start.test.cjs
```

**PG1 no es un permiso ni un comando genérico seguro.** La forma del ejecutor es `OCOTE_RUN_PG_TESTS=1` con pytest, pero necesita un plan aprobado, herramientas/fixture compatibles con la revisión y credencial administrativa temporal capturada directamente por el operador. No habilitarlo en el origen ni con un superusuario runtime. No se ejecuta PG1 por escribir documentación.

El driver existente de entrega tiene esta interfaz exacta, mostrada como **referencia condicionada, no autorización para reusar su captura histórica**:

```bash
PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery_cut2 prepare
PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery_cut2 authorize \
  --approval "__MANIFEST_NUEVO_APROBADO__.json" --execute
PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery_cut2 final-gates \
  --approval "__MANIFEST_NUEVO_APROBADO__.json" --artifacts "__EVIDENCIA_NUEVA_PRIVADA__" --execute
PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery_cut2 revoke
```

No ejecutar esas cuatro líneas indiscriminadamente. `prepare` informa secuencia/contexto sin conexión; `authorize` exige manifest aprobado y entrada local sin eco, sella DPAPI por60min sin renovarlo y no conecta BD; `final-gates` revalida manifest/TTL, ejecuta primero `test_delivery_postgres.py` en UUID aislados y después PG1 completo, comprueba JUnit y revoca en `finally`. El supervisor introduce `PGPASSWORD` solo en el entorno de los hijos. Puede consultar el cluster para inventario/limpieza exacta de UUIDs y se limita a su propósito; no es una promesa de “cero conexión al origen” para cualquier fixture de PG1.

Ese driver conserva contexto/propósito `F7_DELIVERY_CUT1` histórico. **Antes de utilizarlo para0012/Puntos1-4 hay que aprobar un manifest nuevo y revisar expresamente compatibilidad y matriz de pruebas; un manifest antiguo, su TTL o un `prepare` exitoso no sirven como autorización nueva.** No ejecutar helpers apply/final-gates/recovery históricos como actualizador. Para un PG1 de esta rama sin aplicar cambios al origen se requiere el plan aislado específico y la autorización correspondiente; no afirmar que quedó acreditado por PG0.

Validación documental: comprobar un único H1, fences Markdown/JSON válidos, enlaces/anclas existentes, rutas/opciones contra los parsers y catálogo de flags; después `git diff --check` y estado de Git. No lanzar pruebas de negocio o conectar PG solo para verificar documentación. No publicar secretos en un reporte de validación.

### 4.5. Estado exacto y pendientes

La rama actual es `feature/desktop-app`; `master` existe y, en el corte inspeccionado, está dos commits detrás y sin commits exclusivos frente a la feature. El último commit observado es `9e50362`. Esto es evidencia de Git, no un tag comercial, build firmado o instalación cliente.

| Superficie | Estado documentado |
| --- | --- |
| Punto1 | Evidencias privadas por instancia, DACL desde creación, preparación idempotente/metadata/prellenado; Guardar → Probar → Activar y migración de objetos preservados. |
| Punto2 | Cierre visible/estados/IPC y PG propio observado desde arranque y prepare; no force-kill ni PID borrado. |
| Punto3 | Código de bootstrap/instalador offline/Wizard integrado implementado; requiere insumos aprobados y piloto. No hay nuevo EXE autocontenido acreditado. |
| Orientación | `FormNoteComponent` y `FieldHelpComponent` en formularios, tokens OCOTE, ayudas sin submit, foco/contraste probados localmente. |
| Punto4 | Implementado y validado localmente según acta32: español/nombres, soporte secundario y campos backend de lectura aditivos. No es pendiente de reprogramación. |
| Código de esquema | Head `20261130_0012`, compatible para upgrade desde0011 o no-op0012. |
| Base origen | Último inventario documentado0011/72 tablas/12 releases terminales; no se consultó ni actualizó para este manual y no se afirma salud actual. |
| Gates históricos vigentes de acta32 | Angular252/252, Architect production `success=true`, PG0854/109 omitidas/13 advertencias y Ruff backend; no repetidos en esta tarea. No equivalen a PG1/cliente limpio. |

Pendientes reales antes de una entrega oficial:

1. Completar runtime CPython/Tk redistribuible limpio, inventario/hash/licencias y wheelhouse real del lock; revisar avisos de seguridad sin cambiar dependencias o excepciones sin autorización.
2. Corregir y homologar los wrappers Web externos antes de usarlos como guía automática de instalación/actualización; resolver orden de confianza, estado nuevo, TLS/ACL, evidencia de upgrade, restore y despliegue de archivos. No se cambiaron en esta tarea.
3. Construir un ZIP firmado nuevo con el código autorizado y el bundle/EXE nuevo; no renombrar rc1 ni reutilizar manifiestos. Firma/procedencia reales, pública independiente y Authenticode según la política del proveedor.
4. Autorizar y ejecutar la validación real0012/actualización/no-op/preservación en destino aislado; no suponer que la base0011 del desarrollador es virgen ni aplicar ahí por tener un manual.
5. Piloto en PC Windows limpia sin Python ni Internet para instalación desktop, con consentimientos/credenciales humanos; comprobar TLS/CA, estados nuevo/sellado/parcial, evidencias, cierre/reapertura y recuperación. Revisar visualmente Punto4 con datos/roles permitidos en ese piloto y corregir solo hallazgos autorizados.
6. Homologar, donde se contraten, antivirus, proveedores, SMTP/SSO, supervisor/agente, custodia independiente, copia off-host, restauración y capacidad. No extrapolar mocks o excepciones locales a producción.
7. Aprobar aceptación, fusionar a `master` y crear/publicar tag oficial y assets correctos por el proceso acordado. La relación actual permitiría estudiar un fast-forward, pero no se hace automáticamente ni se fuerza una rama si cambió. `release.sh --tag` empuja el tag; no fusiona ni publica una Release con assets.

Las excepciones históricas con vencimiento2026-12-24 no se renuevan por este documento ni autorizan productivo. No presentar ausencia de suplente, un certificado autofirmado o vulnerabilidades conocidas como resueltos por generar un SBOM.

---

## BLOQUE 5: HOJA RAPIDA DE REFERENCIA

**No es una macro para ejecutar completa.** Las filas que cambian estado requieren la autorización, identidad, compatibilidad y precondiciones descritas arriba. Los marcadores no son credenciales o rutas reales.

| Quiero hacer X | Me posiciono en Y | Terminal | Comando Z | Resultado W |
| --- | --- | --- | --- | --- |
| Ver rama/cambios | `ocoteApp` | Git Bash | `git branch --show-current` y `git status --short -- .` | Estado local de Git; no conecta BD. |
| Preparar Python en clon nuevo | `ocoteApp` | Git Bash | `py -3.12 -m venv backend/.venv` y `backend/.venv/Scripts/python -m pip install --require-hashes -r backend/requirements.lock` | Entorno local; no repetir sobre uno existente. |
| Preparar frontend desde lock | `ocoteApp` | Git Bash | `npm ci` | `node_modules`; no cambia el lock deliberadamente. |
| Comprobar PG de desarrollo autorizado | `ocoteApp` | Git Bash | `bash scripts/init-dev.sh --check` | Diagnóstico real PG; no documental, no cliente. |
| Arrancar PG local autorizado | `ocoteApp` | Git Bash | `bash scripts/init-dev.sh` y después `--check` | Desarrollo validado; no migra ni permite retirar PID. |
| Arrancar API desarrollo autorizada | `ocoteApp` | Git Bash | `env -u PGPASSWORD backend/.venv/Scripts/python -m uvicorn app.main:create_app --factory --app-dir backend --host 127.0.0.1 --port 8000 --no-access-log` | API loopback8000 con configuración compatible existente. |
| Abrir SPA desarrollo | `ocoteApp` | Git Bash | `npm start -- --host 127.0.0.1 --port 8443 --ssl --no-open` | `https://localhost:8443/login`; proxy a8000. |
| PG0 | `ocoteApp` | Git Bash | `env -u PGPASSWORD OCOTE_RUN_PG_TESTS=0 PYTHONPATH=backend backend/.venv/Scripts/python -m pytest -q backend/tests` | Pruebas/dobles y casos PG omitidos. |
| Ruff backend | `ocoteApp` | Git Bash | `backend/.venv/Scripts/python -m ruff check backend` | Diagnóstico de estilo, sin fix automático. |
| Ruff desktop | `ocoteApp` | Git Bash | `backend/.venv/Scripts/python -m ruff check --config backend/pyproject.toml desktop` | Misma política para desktop. |
| Coherencia Python | `ocoteApp` | Git Bash | `backend/.venv/Scripts/python -m pip check` | Dependencias instaladas, no auditoría de seguridad. |
| Suite Angular | `ocoteApp` | Git Bash | `CHROME_BIN='C:/Program Files/Google/Chrome/Application/chrome.exe' NG_CLI_ANALYTICS=false npm test -- --watch=false --browsers=ChromeHeadless --progress=false --reporters=dots` | Tests ChromeHeadless. |
| Build producción | `ocoteApp` | Git Bash | `NG_CLI_ANALYTICS=false NG_BUILD_PARALLEL_TS=0 NG_BUILD_MAX_WORKERS=1 node backend/tools/delivery_build.cjs` | `dist/ocote-app/browser` y `architect-result.json`. |
| Planificar PG1 | `ocoteApp` | Git Bash | Sintaxis `tools.delivery_cut2` de4.4, solo con manifest/plan/autorización nuevos | Captura DPAPI/UUID/gates/recibos privados; no autorización por sí misma. |
| Crear una autoridad de firma nueva | `ocoteApp` | Git Bash | `PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery keygen --directory "$LOCALAPPDATA/OCOTE/release-signing"` | Par nuevo privado; no sobrescribir ni distribuir privada. |
| Liberar Web | `ocoteApp`, Git limpio | Git Bash | `bash ~/OCOTE-Releases/release.sh v1.2.0` con versión inédita y gates previos | Cuatro archivos en `~/OCOTE-Releases/v1.2.0`; CMD requiere corrección/homologación. |
| Empaquetar Web directamente | `ocoteApp` | Git Bash | Bloque completo de2.2: `tools.delivery package`, `sign`, `verify-signature` | ZIP/SIG/publica/CMD; no confundir verify con firma. |
| Preparar desktop offline | `ocoteApp` | Git Bash | Comando completo de2.3 de `prepare_payload.py` | Payload externo nuevo, inventario/SBOM/ancla; exige insumos aprobados. |
| Compilar desktop | `ocoteApp` | Git Bash | Comando ISCC de2.3 con `/DDesktopVersion`, `/DOfflinePayload`, `/O` | `OCOTE-Setup.exe` fuera de Git, todavía sujeto a firma/piloto. |
| Comprobar EXE recibido | Carpeta del EXE | `cmd` | `certutil -hashfile OCOTE-Setup.exe SHA256` | Comparación con huella confiable, sin PowerShell. |
| Instalar desktop nuevo | Carpeta del EXE aprobado | Explorador Windows | Doble clic `OCOTE-Setup.exe`, después icono OCOTE | Bootstrap/Wizard humano y estado privado, no una base existente reinicializada. |
| Conocer instalación Web por CMD | Carpeta con cuatro archivos | `cmd` | `ocote-cliente.cmd instalar` | Sintaxis existente, **bloqueada para cliente por los problemas de2.4**. |
| Generar plantillas Web | Carpeta de entrega compatible | `cmd` | `ocote-cliente.cmd plantillas` | `C:\OCOTE\plantillas\operations`; no instala tareas. |
| Solicitar actualización Web | Carpeta de entrega nueva | `cmd` | `ocote-cliente.cmd actualizar` | Sintaxis existente, requiere corrección/homologación del wrapper y ventana aprobada. |
| Reabrir tras upgrade válido | Carpeta de entrega correcta | `cmd` | `ocote-cliente.cmd reabrir` | Valida recibo/TLS/instancia y retira mantenimiento solo si todo coincide. |
| Revisar whitespace | `ocoteApp` | Git Bash | `git diff --check` | Diagnóstico de cambios versionados; no valida por sí solo un archivo nuevo sin seguimiento. |
| Verificar que este manual sea el único cambio | `ocoteApp` | Git Bash | `git status --short -- .` | Debe mostrar solo `?? MANUAL-MAESTRO-OCOTE.md` al terminar esta tarea. |

### Cierre documental

Este archivo es una fotografía temporal del código y de sus límites, no una certificación de instalación ni una autorización para probar los comandos anteriores. Para una operación futura volver a validar versión, locks, wrappers, ancla pública, permisos, cuenta Windows y runbook aplicable. Ante contradicción, conservar estado y evidencia y solicitar la decisión correspondiente; nunca improvisar una opción del CLI o completar un dato real con un ejemplo de este manual.