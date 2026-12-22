# MANUAL MAESTRO OCOTE

**Instalador unico y permisos Windows (2 de diciembre de2026):** [acta40](docs/03-estado-actual-y-roadmap.md#40-acl-de-datos-e-instalador-unico-desktop-2026-12-02) sustituye los accesos/carpetas por version de los antecedentes. El nuevo instalador usa una sola carpeta Programs/OCOTE Desktop y un acceso OCOTE. Solicita cierre normal, comprueba procesos, usa pg_ctl fast para PG propio y desinstala binarios anteriores solo despues de verificar; si algo sigue activo o no es verificable, cancela sin forzar PG.

La opcion predeterminada conserva datos y configuracion y al abrir aplica la actualizacion segura si cambio de version. Instalacion limpia respalda desktop-installation, config y desktop antes de iniciar otro asistente: no elimina la custodia release-signing ni datos del cliente. Recuperar ese respaldo necesita un procedimiento aprobado; no copiar DPAPI a otra identidad sin probarlo.

El launcher no exige ni cambia permisos del padre OCOTE o de Programs/binarios. Normaliza solo los datos privados autorizados y registra etapa/codigo si falla. Se probo triple apertura con ACL Windows heredadas y verificadores nativos;130 pruebas/Ruff/diff aprobados, pero el instalador y la recuperacion reales siguen pendientes de piloto. No EXE instalado ni commit al actualizar este manual.

**Reinstalacion y actualizacion desktop (2 de diciembre de2026):** el nuevo acceso comprueba version firmada y la misma publica del equipo. Conserva certificados, configuracion y datos. Si el intento anterior solo mostro el asistente y nunca creo datos, lo respalda y vuelve a /instalacion con codigo nuevo. Si ya esta instalada, muestra una ventana de actualizacion: pide operador/credenciales SQL de forma privada, comprueba un respaldo cifrado y su recuperacion aislada, actualiza y verifica la reapertura antes de cambiar rutas y abrir acceso. No se salta ese protocolo por tener la misma revision de BD. Ver [recorrido desktop](desktop/README.md#cambiar-de-version-sin-perder-estado) y [acta38](docs/03-estado-actual-y-roadmap.md#38-revinculacion-y-actualizacion-gestionada-de-desktop-2026-12-02).

Cerrar OCOTE antes de instalar/desinstalar. Los accesos y registros nuevos son por version; los desinstaladores antiguos no se corrigen por actualizar el codigo. Downgrade, otra publica, estado inconcluso o mantenimiento quedan bloqueados con mensaje especifico. Si faltan binarios antiguos y tambien la copia de su publica autorizada, pedir recuperacion: no usar la publica nueva como prueba de la anterior. No borrar state, postgres-data, TLS, evidencias o markers para continuar. El flujo se probo con dobles; requiere nuevo paquete y piloto autorizado, no EXE instalado por esta tarea.

**Actualizacion de herramientas (2 de diciembre de2026):** los scripts ahora viven en [packaging](packaging/README.md), dentro del repositorio. OCOTE-Releases solo almacena insumos y entregables; si se elimina, se regenera con `bash packaging/prepare-offline-inputs.sh`. No genera claves ni instala EXE. Las entregas Web agregan el wrapper ocote-cliente.cmd al comando principal y a las huellas: seis archivos en total. Las herramientas no crean tags ni publicaciones; esas acciones son separadas.

## Alcance, fecha y forma de usarlo

Guía para **quien ofrece OCOTE**, **quien lo instala y administra** y **quien continúa su desarrollo**. Actualizada el **1 de diciembre de 2026**, después de la migración a **Python3.13.12 de64 bits**, en la rama `feature/desktop-app`, commit `d6ff811`.

Este manual se redactó mediante inspección de archivos, sin ejecutar sus órdenes de instalación, pruebas de negocio, compilación, firma, servicios o base de datos. **Los comandos siguientes son instrucciones para futuras operaciones autorizadas, no acciones realizadas al elaborar este documento.** Un manual no concede permisos administrativos ni renueva las autorizaciones anteriores.

La raíz operativa es `C:\Users\XML0234\Documents\personal\productividad-app\ocoteApp`. La raíz Git real es su carpeta padre, `C:\Users\XML0234\Documents\personal\productividad-app`; por eso Git puede mostrar rutas con el prefijo `ocoteApp/`. Salvo indicación contraria, todos los comandos de desarrollo se ejecutan **dentro de `ocoteApp`**. Este archivo se coloca allí, junto a `AGENTS.md` y `package.json`.

Fuentes inspeccionadas: [AGENTS.md](AGENTS.md), [SDD](docs/01-spec-driven-development.md), [arquitectura](docs/02-arquitectura.md), [estado y roadmap](docs/03-estado-actual-y-roadmap.md), [entorno](docs/04-entorno-y-portabilidad.md), [entrega y actualizaciones](docs/05-paquetizacion-instalacion-y-actualizaciones.md), [guía desktop](desktop/README.md), el código actual de empaquetado, bootstrap, instalación, validación de archivos y catálogo de módulos; también las copias externas de `release.sh` y `ocote-cliente.cmd` en `C:\Users\XML0234\OCOTE-Releases`.

**Qué está listo:** el entorno de desarrollo ya usa Python3.13.12; se conservaron las60 versiones de bibliotecas aprobadas. Los componentes necesarios para preparar un escritorio sin Internet ya existen en una carpeta separada de los antiguos312. Las mejoras de nombres en español, ayuda en formularios, evidencias privadas y cierre visible están implementadas. La migración pasó863 pruebas locales;109 pruebas que necesitan PostgreSQL real no se ejecutaron.

**Qué falta:** aprobar los componentes para distribución al cliente, generar una entrega nueva firmada para313, preparar el EXE nuevo y probar instalación/actualización/recuperación en equipos limpios. Los servicios externos y la operación empresarial necesitan sus propias pruebas y responsables. Tener código y pruebas locales no significa que OCOTE ya esté certificado para producción.

**Qué cambió en la entrega Web:** el comando principal ahora es `ocote-web-instalar.cmd`. Comprueba la firma y la versión de Python antes de extraer el paquete. El nombre antiguo `ocote-cliente.cmd` solo es un acceso al nuevo comando, no un instalador independiente. Las copias dentro de entregas anteriores no se actualizaron automáticamente.

La fuente del cambio de Python es [acta33](docs/03-estado-actual-y-roadmap.md#33-migracion-controlada-a-python31312-2026-12-01); [acta32](docs/03-estado-actual-y-roadmap.md#32-presentacion-en-espanol-y-nombres-legibles-2026-12-01) describe los textos y nombres. Las actas antiguas conservan historia. Si discrepan con esta guía, revisar [AGENTS.md](AGENTS.md) y el estado vigente antes de actuar.

### Cómo leer esta guía

- **Proveedor/comerciante:** bloques1 y2, más la lista de pendientes de4.5.
- **Usuario/administrador:** bloque3. No necesita ejecutar comandos de construcción.
- **Desarrollador/relevo:** bloque4 y los comandos del bloque5.

### Palabras que aparecerán

| Palabra | Significado sencillo |
| --- | --- |
| Paquete o ZIP firmado | Archivos de una versión de OCOTE, acompañados de una comprobación de su origen. |
| Firma y clave pública | Permiten comprobar que el paquete corresponde al emisor aprobado y no fue alterado. La clave privada sirve para firmar y nunca se entrega al cliente. |
| Huella o SHA256 | Identificador calculado a partir de un archivo. Se compara con una huella recibida por un canal confiable. |
| Runtime | Python y las bibliotecas que necesita OCOTE para funcionar. |
| Wheelhouse | Carpeta con bibliotecas listas para instalar sin descargarlas de Internet. |
| Piloto | Prueba controlada en un equipo y con un operador reales, antes de entregar oficialmente. |
| Homologación | Aprobación de uso después de comprobar instalación, seguridad, recuperación y condiciones del cliente. |
| Mantenimiento | Bloqueo temporal de nuevas escrituras para actualizar o recuperar con seguridad. |
| Fallar cerrado | Si algo no se puede verificar, OCOTE se detiene; no reduce la seguridad para continuar. |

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

OCOTE tiene **29 módulos opcionales incluidos en el código**, según [su catálogo](backend/app/schemas/enterprise.py). Cada módulo tiene un interruptor de activación, llamado técnicamente *flag*. Incluirlo no significa que esté encendido o que un proveedor externo esté configurado y probado. Si está apagado o falta su configuración, la función no se ofrece.

Son funciones base: acceso y sesiones, Planes, Objetivos, Tareas, Departamentos, Usuarios, Parámetros, Prioridades, Periodos, Etapas, Transiciones, Auditoría, Seguridad, imagen institucional, responsables de recuperación y configuración de archivos/antivirus. No tienen un interruptor independiente con esos nombres. No es necesario buscar un módulo llamado `plans`, `tasks`, `evidence` o `branding`.

#### A. Operación diaria esencial

| Módulo (código para soporte) | Función y problema que resuelve |
| --- | --- |
| Subtareas (`subtasks`) | Divide una tarea en partes realizables y permite registrar su terminación sin perder la tarea principal. |
| Solicitudes de fecha (`due_date_requests`) | Formaliza cambios de compromiso; evita acuerdos informales sin historial. |
| Tablero Kanban (`kanban`) | Muestra trabajo por etapas y permite movimientos autorizados con motivo y evidencia cuando corresponda. |
| Línea de tiempo (`timeline`) | Muestra periodos y compromisos; facilita detectar carga y fechas sin moverlas por arrastre. |
| Calendario (`calendar`) | Calcula fechas con el calendario acordado; no reprograma compromisos guardados. |
| Analítica (`analytics`) | Resume ejecución, avance y puntualidad dentro de lo que puede consultar cada rol. |
| Evaluaciones (`evaluations`) | Prepara y cierra evaluaciones departamentales, conservando una fotografía del periodo concluido. |
| Exportaciones (`exports`) | Entrega consultas y evaluaciones permitidas en archivos; informa si un resultado supera los límites, no lo recorta silenciosamente. |

#### B. Opcionales internos

| Módulo (código para soporte) | Función y problema que resuelve |
| --- | --- |
| Comentarios (`comments`) | Conversación ligada a objetivos o tareas, con respuestas, menciones y revisiones. |
| Dependencias (`dependencies`) | Impide completar trabajo que depende de tareas aún pendientes. |
| Impedimentos (`impediments`) | Registra bloqueos, responsables, gravedad y resolución; explica por qué el trabajo no puede continuar. |
| Etiquetas (`tags`) | Clasifica registros sin duplicar la estructura de departamentos y planes. |
| Campos personalizados (`custom_fields`) | Añade datos definidos por la organización, con tipos y límites; no ejecuta reglas arbitrarias. |
| Plantillas (`templates`) | Reutiliza una estructura aprobada para crear trabajo nuevo; no añade ejemplos a la base del cliente automáticamente. |
| Recurrencia (`recurrence`) | Genera trabajo repetitivo con reglas y ejecución programada aprobadas; requiere un responsable. |
| Búsqueda (`search`) | Encuentra solo información que el usuario tiene permiso de consultar. |
| Vistas guardadas (`saved_views`) | Conserva filtros según permisos; evita repetir una consulta habitual. |
| Notificaciones (`notifications`) | Gestiona bandeja y preferencias internas; necesita reglas y procesamiento, no solo activar el módulo. |
| Importaciones (`imports`) | Revisa CSV/Excel, muestra una simulación y permite confirmar lotes sin capturas repetitivas. |
| Reportes ejecutivos (`executive_reports`) | Genera PDF/Excel desde evaluaciones finales sin alterar la fotografía histórica. |
| Operaciones avanzadas (`advanced_operations`) | Muestra salud, solicitudes de respaldo y conservación. El programa externo que ejecuta respaldos debe instalarlo y probarlo TI. |

#### C. Integraciones y servicios externos

| Módulo (código para soporte) | Función y condición externa |
| --- | --- |
| Integraciones (`integrations`) | Permite configurar servicios externos; no inventa destinos, contraseñas ni permisos. |
| Avisos por correo (`email_notifications`) | Envía mediante correo SMTP aprobado; necesita también integraciones, notificaciones y conexión segura. |
| Mensajería corporativa (`corporate_messaging`) | Envía avisos a Slack, Teams o Telegram aprobados; no conecta cualquier dirección libremente. |
| Suscripción de calendario (`calendar_feeds`) | Publica un calendario personal de solo lectura y revocable; no cambia OCOTE desde otra aplicación. Necesita `calendar`. |
| Acceso institucional (`sso`) | Usa el proveedor de identidad aprobado por TI (OIDC/SAML/LDAP). Mantiene acceso local de emergencia; no crea administradores por coincidencia de correo. |
| GitHub/GitLab (`devops`) | Vincula trabajo y recibe eventos controlados; no incluye Bitbucket ni sincronización ilimitada. |
| Claves para servicios (`api_keys`) | Da acceso limitado a programas externos, con dueño, redes y departamentos permitidos; no usa la sesión de una persona. |
| Avisos a sistemas externos (`outgoing_webhooks`) | Envía mensajes firmados con seguimiento y reintentos. El destino debe contemplar mensajes repetidos. |

El almacenamiento local, S3 compatible y Azure Blob son proveedores, no flags separados. Los validadores tipados son `windows_defender`, `clamav` y `structural_only`; tampoco son flags del catálogo. La selección de un módulo nunca sustituye Guardar, Probar y Activar el proveedor correspondiente.

### 1.3. Modalidades de entrega y responsabilidades

| Aspecto | Escritorio Local Offline | Servidor Web empresarial con PostgreSQL local | Servidor Web con PostgreSQL externo/nube |
| --- | --- | --- | --- |
| Entregable | `OCOTE-Setup.exe` nuevo, una vez completados los insumos y gates; hoy no se declara generado. | ZIP firmado, SIG, pública aprobada y CMD del canal Web, sujeto a las advertencias de este manual. | Los mismos archivos Web; la base y conectividad las prepara TI/DBA. |
| Uso | Icono OCOTE, Edge/Chrome en modo App y perfil propio. | Navegadores de usuarios contra un HTTPS institucional. | Igual; la API conecta a la base externa, no el navegador directamente. |
| Python en cliente | Incluido en el EXE previsto: Python3.13.12 de64 bits, con ventanas y bibliotecas necesarias. | Python3.13.12 de64 bits en el servidor y biblioteca `cryptography` confiable para comprobar la firma antes de instalar. Los navegadores no necesitan Python. | Igual que Web local. |
| PostgreSQL | Portable firmado; el Wizard puede crear únicamente un cluster nuevo privado. | Portable propio aprobado o servicio PG18 preparado por TI, con supervisión definida. | PG18 compatible, `btree_gist`, roles separados, CA/hostname, red aprobada y endpoint directo para migración. |
| Internet | No se necesita para instalar el paquete offline aprobado ni usar funciones internas locales; los servicios externos sí necesitan conexión a sus destinos. | La instalación descarga bibliotecas salvo que TI indique una carpeta offline completa con `OCOTE_WEB_WHEELHOUSE`. Python y el verificador deben existir previamente. | Se necesita conexión aprobada con la base; no implica publicar OCOTE en Internet. |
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

**Cliente Web recibe una carpeta de la versión con seis archivos:** `ocote-<version>.zip`, `ocote-<version>.zip.sig`, `ocote-release-public.pem`, `ocote-web-instalar.cmd`, `ocote-cliente.cmd` y `SHA256SUMS.txt`. Los primeros cuatro son el flujo principal; el quinto es acceso de compatibilidad y el sexto registra huellas. La clave pública y las huellas se confirman por otro canal. No entregar solo `ocote-cliente.cmd`: necesita el comando nuevo junto a él. Las entregas anteriores no se actualizan automáticamente.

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
| `packaging/prepare-offline-inputs.sh` | Fuente en Git para regenerar Python313, wheels, licencias e inventarios externos. |
| `packaging/build-web.sh`, `packaging/build-desktop.sh` | Fuentes en Git para generar entregas; no necesitan scripts maestros fuera del repo. |
| `packaging/ocote_release_tools.py`, `packaging/ocote_web_bootstrap.py` | Generador y fuente del verificador que se incrusta con la pública vigente en cada entrega. |
| `C:\Users\XML0234\OCOTE-Releases\<version>\web\` | Entrega Web terminada con seis archivos; CMD principal y wrapper se generan aquí. Exige salida nueva. |
| `C:\Users\XML0234\OCOTE-Releases\<version>\desktop\` | Entrega de escritorio terminada: EXE y huella. Exige salida nueva. |
| `%LOCALAPPDATA%\OCOTE\release-signing` | Directorio de firma que usa el wrapper por defecto; `OCOTE_SIGNING_DIR` permite otro directorio aprobado. No se lee su contenido secreto para este manual. |
| `backend\.venv\Scripts\python.exe` | Python del entorno de desarrollo/release, no runtime cliente redistribuible. |
| `dist\ocote-app\browser\` | Frontend de producción generado por Architect. |
| `dist\ocote-app\architect-result.json` | Recibo de build que genera `backend/tools/delivery_build.cjs`. |
| `database\postgres\{bin,lib,share}\` | Insumo portable de desarrollo/release; nunca incluir `database\data`. |
| `database\data\`, `database\logs\` | Cluster/logs de desarrollo; no tocar ni copiar como distribución cliente. |
| `C:\Users\XML0234\OCOTE-Releases\offline-inputs\python31312\` | Componentes313 preparados: `python-runtime`, `wheelhouse`, inventarios y huellas. Todavía requieren aprobación de distribución/piloto. |
| `C:\Users\XML0234\OCOTE-Releases\migration-python313-20261201\` | Copias de los scripts originales, entorno312 anterior y constancia de la migración. No se distribuye al cliente. |
| `C:\Users\XML0234\OCOTE-Releases\<version>\offline-payload\` | Staging desktop de ejemplo fuera de Git; el builder exige salida nueva. No reutilizar si contiene `failed.json`/`building.json`. |
| `desktop\dist\OCOTE-Setup.exe` | Salida por defecto de Inno; usar `/O` para ubicarla fuera de Git, como se muestra abajo. |
| `C:\OCOTE\versions\<hash-manifest>\release\` | Aplicación Web verificada, separada por versión. Su Python está en `backend\.venv\Scripts\python.exe`. No se instala en una carpeta fija `app`. |
| `C:\OCOTE\web-profile.json` | Registro de rutas de la instalación Web. TI lo consulta; no debe inventar ni editar sus identidades. |
| `C:\OCOTE\delivery\<hash-manifest>\` | Copia persistente del ZIP, firma y pública de la versión. |
| `C:\OCOTE\state\` | Estado Web elegido por CMD; debe ser **inexistente antes de Setup**. No crearlo anticipadamente. |
| `C:\OCOTE\tls\{ca.crt,server.crt,server.key}` | Certificados y llave del servidor. Para localhost el bootstrap usa CA y servidor distintos; para un dominio empresarial TI prepara y aprueba HTTPS. No se instala confianza Web automáticamente. |
| `C:\OCOTE\logs\setup.log` | Log técnico del Setup iniciado por el CMD. |
| `C:\OCOTE\evidencia-upgrade\<UUID>\complete.json` | Resultado de un intento de actualización; cada intento tiene carpeta propia. |
| `C:\OCOTE\pending-update.json` | Seguimiento de una actualización hasta su reapertura verificada. No borrarlo para repetir el intento. |
| `C:\OCOTE\plantillas\<UUID>\operations\` | Plantillas de operación generadas, no tareas ya instaladas. |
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

Antes de generar una entrega: código revisado en la rama aprobada, Git limpio, bibliotecas aprobadas, entorno Python313 y herramientas Angular preparados, PostgreSQL portable aprobado si se ofrece Local, claves de firma bajo custodia y versión nueva. Si este manual u otro archivo aparece como cambio pendiente, resolverlo mediante el proceso de revisión acordado; no borrarlo ni hacer un commit automático para forzar el build.

Comando recomendado, solo para una futura entrega autorizada:

```bash
bash packaging/build-web.sh v1.2.0-rc3
```

`v1.2.0-rc3` es solo un ejemplo; si ya se utilizó, elegir una versión nueva, por ejemplo rc4. Los generadores versionados reciben únicamente `<version>`, no --tag ni --postgres-dir. Al crear un ZIP incluyen el PostgreSQL portable de `database/postgres`. No dependen del antiguo release.sh externo, eliminado con la carpeta anterior.

Resultado: `~/OCOTE-Releases/v1.2.0-rc3/web/`, con ZIP, firma, pública, comando Web y lista de huellas. Si no existe un ZIP compatible de esa versión, primero comprueba código/dependencias y pruebas locales, construye Angular y crea/firma un ZIP en una carpeta de trabajo privada. Si ya existe un ZIP, comprueba firma, Python3.13.12 y capacidad de instalación antes de reutilizarlo. La suite Angular completa sigue siendo una revisión previa aparte. Nunca renombrar un ZIP312 para hacerlo pasar por313.

Las herramientas versionadas solo construyen entregables: no aceptan --tag, fusionan ramas ni publican en GitHub. El titular aprueba y realiza esas operaciones por separado.

Equivalente directo del empaquetado/firma, desde la misma carpeta y con salida nueva ya elegida. Los nombres de privada/pública siguientes son los producidos por `keygen`; confirmar las rutas de la custodia real sin imprimir la privada:

```bash
set -euo pipefail
OUT="$HOME/OCOTE-Releases/v1.2.0-rc3/web"
KEY_DIR="${OCOTE_SIGNING_DIR:-$LOCALAPPDATA/OCOTE/release-signing}"
if [[ -e "$OUT" ]]; then printf '%s\n' 'La salida ya existe; elige otra versión'; exit 1; fi
mkdir -p "$OUT"
NG_CLI_ANALYTICS=false NG_BUILD_PARALLEL_TS=0 NG_BUILD_MAX_WORKERS=1 \
  node backend/tools/delivery_build.cjs
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery package \
  --build dist/ocote-app/browser --postgres-dir database/postgres \
  --application-version 1.2.0-rc3 \
  --output "$OUT/ocote-v1.2.0-rc3.zip"
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery sign \
  "$OUT/ocote-v1.2.0-rc3.zip" --private-key "$KEY_DIR/signing-private.pem" \
  --signature "$OUT/ocote-v1.2.0-rc3.zip.sig"
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery verify \
  "$OUT/ocote-v1.2.0-rc3.zip"
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery verify-signature \
  "$OUT/ocote-v1.2.0-rc3.zip" --public-key "$KEY_DIR/signing-public.pem" \
  --signature "$OUT/ocote-v1.2.0-rc3.zip.sig"
cp "$KEY_DIR/signing-public.pem" "$OUT/ocote-release-public.pem"
env -u PGPASSWORD backend/.venv/Scripts/python -I -B \
  packaging/ocote_release_tools.py render-web --output "$OUT/ocote-web-instalar.cmd"
pushd "$OUT"
sha256sum ocote-v1.2.0-rc3.zip ocote-v1.2.0-rc3.zip.sig \
  ocote-release-public.pem ocote-web-instalar.cmd ocote-cliente.cmd > SHA256SUMS.txt
popd
```

El bloque directo es una alternativa avanzada, no otro paso después del generador. Usa una salida y versión nuevas, la misma clave pública aprobada en el verificador y el ZIP. Antes de entregar, crea también la lista de huellas de sus cuatro archivos. `verify` comprueba contenido; `verify-signature` comprueba la firma. Para evitar olvidos, se recomienda el generador Web. El CLI directo permite omitir `--postgres-dir` si TI proveerá la base; el generador actual no ofrece esa opción y el escritorio offline exige portable.

Primera creación de claves, **solo si se aprueba crear una autoridad nueva y no existe la custodia**:

```bash
env -u PGPASSWORD PYTHONPATH=backend backend/.venv/Scripts/python -m tools.delivery keygen \
  --directory "$LOCALAPPDATA/OCOTE/release-signing"
```

No recrear claves para resolver que falta acceso a una privada existente. `keygen` exige carpeta nueva privada fuera de Git. La pública correspondiente debe ser aprobada y distribuida de forma independiente.

### 2.3. Preparar OCOTE-Setup.exe offline

**Antes de compilar:** ya hay una copia limpia de Python3.13.12/Tcl-Tk8.6.15 y60 bibliotecas verificadas, con inventarios, huellas y licencias, en `offline-inputs/python31312`. Se prepararon a partir del Python corporativo para pruebas, no como una distribución comercial aprobada. Falta aprobar su procedencia/redistribución y generar un ZIP nuevo firmado313. Inno7 y `Spanish.isl` estaban disponibles en el corte documentado; el responsable debe comprobarlos en su equipo de construcción.

Insumos obligatorios:

1. ZIP Web vigente firmado con cadena `20261130_0012`, portable PG y backend que contenga `Setup.prepare_evidence` de Punto1; SIG y pública aprobada. El builder comprueba esa capacidad. La capa desktop de Punto3 se copia por separado desde el código actual: no se afirma que `tools.delivery package` incluya `desktop/` dentro del ZIP Web. Para entregar el estado actual también debe incluirse la UI/nombres de Punto4 y la orientación de formularios.
2. Python3.13.12 de64 bits completo, con Tcl/Tk8.6 y `python313.dll`. Debe abrir sus ventanas usando únicamente archivos dentro de su propia carpeta. No sirve una `.venv` ni un Python mínimo sin soporte de ventanas.
3. Inventario `format=ocote-python313-tk-v1`, `python_version=3.13.12`, archivos con tamaños/huellas y componentes con licencias reales. La huella se aprueba por un canal independiente. Python base no contiene paquetes ajenos; se añaden las bibliotecas aprobadas durante la preparación del instalador.
4. Wheelhouse compatible con todos los pins/hashes del `backend/requirements.lock` **incluido en el ZIP**; solo `.whl`, sin sdists, con licencias reales. El lock actual abarca también herramientas de pruebas/build: el builder no lo reduce silenciosamente.
5. Equipo de construcción Windows de64 bits/Python3.13.12 con herramientas aprobadas e Inno Setup7 en español. Aprobar distribución, avisos legales y riesgos de seguridad.

**Camino recomendado, después de aprobar los insumos:** desde `ocoteApp`, Git Bash y Git limpio:

```bash
bash packaging/build-desktop.sh v1.2.0-rc3
```

Prepara/verifica el paquete y compila el EXE; no instala ni ejecuta ese EXE. Guarda el resultado en `~/OCOTE-Releases/v1.2.0-rc3/desktop/`. Los componentes actuales están marcados para piloto: el generador solo permite versiones de prueba como `-rc3`, no una versión final sin ese sufijo. No quitar esa marca para evitar la aprobación. Web y desktop pueden compartir el ZIP de una misma versión, pero cada salida debe ser nueva.

**Alternativa manual para el responsable técnico:** los siguientes pasos muestran preparación e Inno por separado. No ejecutarlos además del generador sobre la misma salida.

**Desde `ocoteApp`, Git Bash**, usar una salida nueva. Sustituir `HUELLA_SHA256_APROBADA` por64 caracteres hexadecimales aprobados; no es un valor ejecutable de ejemplo:

```bash
backend/.venv/Scripts/python desktop/installer/prepare_payload.py \
  --artifact "C:/Users/XML0234/OCOTE-Releases/v1.2.0-rc3/web/ocote-v1.2.0-rc3.zip" \
  --signature "C:/Users/XML0234/OCOTE-Releases/v1.2.0-rc3/web/ocote-v1.2.0-rc3.zip.sig" \
  --public-key "C:/Users/XML0234/OCOTE-Releases/v1.2.0-rc3/web/ocote-release-public.pem" \
  --python-runtime "C:/Users/XML0234/OCOTE-Releases/offline-inputs/python31312/python-runtime" \
  --runtime-inventory "C:/Users/XML0234/OCOTE-Releases/offline-inputs/python31312/python-runtime-inventory.json" \
  --runtime-inventory-sha256 HUELLA_SHA256_APROBADA \
  --wheelhouse "C:/Users/XML0234/OCOTE-Releases/offline-inputs/python31312/wheelhouse" \
  --output "C:/Users/XML0234/OCOTE-Releases/v1.2.0-rc3/offline-payload"
```

El builder verifica firma/ZIP antes de preparar dependencias, copia/verifica runtime, instala wheels offline con hashes, compara pins/licencias y ejecuta sonda de parche Python exacto/x64/Tcl/imports y `pip check`. Produce `python/`, `desktop/`, `delivery/{release.zip,release.zip.sig,public.pem}`, `runtime-inventory.json`, `sbom.cdx.json`, `offline-manifest.json` y `desktop/offline-anchor.sha256`. Un intento con `building.json` o `failed.json` no se distribuye ni reutiliza.

**Icono:** `desktop/assets/ocote.ico` ya es el insumo de la plantilla. No regenerarlo en cada liberación ni modificar logos oficiales. Si se aprueba comprobar una derivación, el script admite esta salida externa; generarla no cambia por sí sola el icono que consume Inno:

```bash
backend/.venv/Scripts/python desktop/installer/build_icon.py \
  --source public/logos/ocote-icon.png \
  --output "C:/Users/XML0234/OCOTE-Releases/v1.2.0-rc3/staging/ocote.ico"
```

**Compilación, desde `ocoteApp`, Git Bash**, únicamente con el payload aprobado y completo:

```bash
ISCC='C:/Users/XML0234/AppData/Local/Programs/Inno Setup 7/ISCC.exe'
MSYS_NO_PATHCONV=1 "$ISCC" \
  /DDesktopVersion=1.2.0-rc3 \
  '/DOfflinePayload=C:/Users/XML0234/OCOTE-Releases/v1.2.0-rc3/offline-payload' \
  '/OC:/Users/XML0234/OCOTE-Releases/v1.2.0-rc3/desktop' \
  desktop/installer/ocote-desktop.iss
```

Banderas `/D` vigentes de esta plantilla: **`DesktopVersion` y `OfflinePayload`**. `/O` es la opción de Inno para salida. No acepta las antiguas definiciones de ZIP/SIG/pública/CMD por separado. `Spanish.isl` se resuelve desde `compiler:Languages\Spanish.isl`. El instalador copia el payload, crea accesos del usuario y puede abrir OCOTE al terminar; no importa tareas, ejecuta CMD oculto ni migra una instalación existente por compilar.

Resultado del ejemplo: `C:\Users\XML0234\OCOTE-Releases\v1.2.0-rc3\desktop\OCOTE-Setup.exe`. Después de aplicar la firma Windows aprobada, calcular la huella del archivo **final ya firmado**, en Git Bash:

```bash
cd /c/Users/XML0234/OCOTE-Releases/v1.2.0-rc3/desktop
sha256sum OCOTE-Setup.exe > OCOTE-Setup.exe.sha256
sha256sum --check OCOTE-Setup.exe.sha256
```

La firma Authenticode modifica el EXE: no conservar como definitiva una huella calculada antes de firmarlo. En un cliente solo con `cmd`, sin PowerShell, `certutil -hashfile OCOTE-Setup.exe SHA256` permite comparar el hash con el recibido por canal confiable. No presenta por sí solo prueba de autenticidad.

### 2.4. Actualizar clientes sin perder datos

Una versión nueva `v1.x.y` significa build/paquete/firma/recibos nuevos; no renombrar un ZIP anterior. El código actual admite fuentes `20261126_0011` y `20261130_0012` hacia `20261130_0012`, con no-op si ya está aplicado. Eso no autoriza ejecutar código0012 contra un origen0011 sin el upgrade controlado.

**Regla principal:** no actualizar una empresa mientras haya personas o procesos escribiendo datos, ni sin comprobar que el respaldo realmente se puede recuperar. La actualización debe conservar datos, archivos adjuntos, historial, contraseñas protegidas y certificados. Un fallo deja la instalación bloqueada para revisión; no autoriza a restaurar sobre los datos reales ni a quitar el mantenimiento manualmente.

El nuevo comando Web genera una base temporal con el nombre exigido (`ocote_f2_restore_` más32 caracteres hexadecimales) y una carpeta nueva por intento. El responsable no debe sustituirlos por la base real ni borrar un intento fallido para empezar de nuevo.

**Proceso actual, explicado sin comandos:**

1. TI aprueba la ventana, el operador y la versión; prepara una copia recuperable de todos los datos y materiales de recuperación.
2. Detiene la API y los procesos programados que escriben. El actualizador no los fuerza ni los detiene por sí mismo.
3. El comando Web verifica el paquete nuevo, prepara su aplicación y bibliotecas en una carpeta de versión distinta y conserva la versión anterior.
4. El proceso de actualización comprueba un respaldo cifrado y su recuperación en una base temporal antes de modificar el destino autorizado; conserva historial, evidencias, configuración y claves.
5. Guarda el resultado y deja registro de la actualización pendiente. Un fallo conserva registros/mantenimiento: se investiga, no se borra el estado.
6. TI inicia **la API de la nueva carpeta** en mantenimiento, siguiendo las rutas que muestra el comando y el perfil registrado. No se inicia automáticamente por terminar la actualización.
7. Ejecuta `reabrir`. Solo se retira el mantenimiento si coinciden versión, instancia, resultado y salud HTTPS.

Los fallos del CMD antiguo descritos en versiones anteriores de este manual no describen los scripts maestros actuales: fueron reemplazados. Las copias antiguas dentro de entregas312 siguen siendo históricas. **El flujo nuevo todavía requiere pruebas reales de cliente/recuperación y aprobación de operación.** En particular, no se da por probada aquí una actualización de una instalación312 existente a313: necesita su propio plan compatible; no se reemplaza su verificador ni su estado a mano.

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
3. Abrir **OCOTE**. Antes de iniciar la aplicación, comprueba que Python y el paquete firmado sean los aprobados y no estén alterados. La seguridad depende también de haber recibido un instalador confiable.
4. Dejar que prepare sus carpetas y certificados privados para HTTPS local. Si encuentra un certificado incompleto, vencido o diferente, se detiene para revisión; no lo sustituye a escondidas.
5. Responder a la solicitud de confiar en el certificado local para **el usuario Windows actual**. Rechazar no baja la seguridad y puede impedir que el navegador abra el sitio. El acceso **Confiar CA local de OCOTE** permite volver a solicitarlo. No cambia automáticamente la confianza de todo el equipo.
6. Si el estado no existe, OCOTE muestra `/instalacion` en su misma ventana App y presenta localmente el código temporal de15min. Introducirlo en el Wizard; no enviarlo por chat ni pegarlo en una URL. La carpeta de evidencias se prepara usando el UUID real que asigna Setup, no una identidad ficticia del instalador.
7. Elegir Local o Servidor externo. Local propone puerto5432, carpeta relativa `postgres-data`, base fija `ocoteAppDatabase` y tres contrasenas distintas fuertes para postgres/migrador/runtime. Externo requiere datos y roles del DBA/CA `verify-full`. El puerto HTTPS8443 no es el puerto PG.
8. Validar o probar; capturar nombre/correo/contrasena/confirmación del primer Administrador, zona horaria oficial y motivo; revisar y confirmar el destino nuevo y sellado. No se precargan personas, catálogos ni configuración de negocio.
9. Tras sellar, el dispatch existente activa el runtime y el navegador continúa a `/login` en la misma ventana. En posteriores aperturas un estado sellado va directo al runtime. Estado parcial, mantenimiento, `local-failure.json` o bootstrap interrumpido bloquean para recuperación; no borrar carpetas para que parezca nuevo.
10. Al cerrar, esperar **“Cerrando OCOTE y deteniendo servicios...”**. Se detienen cooperativamente solo los procesos propios verificados; un runtime o cluster preexistente y Remote no se poseen ni se apagan. Una reapertura rápida espera por IPC y no crea otra API.

**Configurar OCOTE (avanzado)** es opcional, no un requisito de captura de nueve rutas. El perfil del navegador es exclusivo; no usar el perfil personal ni eludir advertencias TLS con flags de navegador.

### 3.2. Web/Servidor: qué hace TI y qué hace el administrador

**Antes de instalar, TI prepara:** una cuenta Windows persistente, Python3.13.12 de64 bits, la biblioteca `cryptography` aprobada para comprobar firmas, HTTPS y la conexión a PostgreSQL. Si no habrá Internet, prepara también todas las bibliotecas del paquete en una carpeta offline. El verificador no descarga sus propios requisitos desde un ZIP todavía sin comprobar.

Recibir juntos los seis archivos descritos en1.4, con **un solo ZIP** por carpeta. Comprobar emisor, firma y huellas; no usar los comandos de una entrega anterior con un paquete nuevo ni sustituir la pública por otra sin aprobación.

Para una futura instalación autorizada, abrir **Símbolo del sistema (`cmd`)** en la carpeta recibida. Ejemplo de ubicación elegida por TI:

```bat
cd /d C:\OCOTE\entregas\v1.2.0-rc3\web
ocote-web-instalar.cmd instalar
```

El proceso comprueba el paquete, prepara una carpeta por versión y sus bibliotecas, configura las rutas privadas y abre el asistente de instalación. El estado debe ser nuevo: **no crear `C:\OCOTE\state` anticipadamente**. Introducir el código temporal solo en el asistente, después los datos de conexión y del primer Administrador. No enviar ese código ni contraseñas por chat. Una instalación interrumpida se investiga; no se repite borrando sus carpetas.

La instalación nueva termina con un estado protegido y una cuenta Administrador. TI debe disponer el inicio posterior de la API mediante su supervisor aprobado; cerrar el asistente no instala automáticamente un servicio permanente. El comando Web no tiene una opción `iniciar`.

Los demás comandos tienen momentos distintos; **no se ejecutan todos seguidos**:

| Acción | Comando en la carpeta de entrega | Cuándo usarlo |
| --- | --- | --- |
| Preparar tareas de operación | `ocote-web-instalar.cmd plantillas` | Genera archivos para que TI los revise e instale; no activa tareas por sí solo. |
| Actualizar | `ocote-web-instalar.cmd actualizar` | Solo con instalación completa, versión nueva aprobada y API/procesos programados detenidos. Sigue el proceso de2.4. |
| Volver a permitir trabajo | `ocote-web-instalar.cmd reabrir` | Después de una actualización válida y con la API nueva funcionando en mantenimiento. |

**Ajustes que administra TI antes de instalar:**

| Variable | Para qué sirve |
| --- | --- |
| `OCOTE_WEB_HOME` | Carpeta privada de instalación; por defecto `C:\OCOTE`. No cambia las rutas de una instalación existente por sí sola. |
| `OCOTE_WEB_ORIGIN` | Dirección HTTPS del sitio; por defecto `https://localhost:8443`. |
| `OCOTE_WEB_PORT` | Puerto local de la API. Por defecto el indicado en la dirección HTTPS, o443 si no aparece. |
| `OCOTE_WEB_BEHIND_PROXY` | `1` solo cuando TI preparó un intermediario HTTPS aprobado; `0` para HTTPS directo. |
| `OCOTE_WEB_WHEELHOUSE` | Carpeta offline de bibliotecas aprobadas. Sin ella se usa PyPI para instalarlas. |
| `OCOTE_WEB_PG_BIN` | Binarios PostgreSQL aprobados para actualizar si el paquete no incluye los propios. |

Para una empresa, TI elige dominio, certificado, red y supervisor. Ejemplo: usuarios en `https://ocote.empresa.example`, proceso interno en `127.0.0.1:8000`. Se configuran origen, puerto e intermediario juntos; encender una variable no crea HTTPS ni DNS. Nunca exponer directamente el puerto interno HTTP ni PostgreSQL a los usuarios.

El administrador y los usuarios entran en la dirección HTTPS acordada. No necesitan Python en sus puestos de navegador. Las instrucciones técnicas de inicio/actualización están en [la guía de entrega](docs/05-paquetizacion-instalacion-y-actualizaciones.md) y [la guía backend](backend/README.md); TI debe prepararlas con las rutas reales del perfil, no con una carpeta fija antigua `C:\OCOTE\app`.

**Estado de aprobación:** el flujo nuevo tiene comprobaciones locales y lectura de código, pero no instalación/actualización de cliente certificada. Este ejemplo explica el procedimiento futuro; actualizar el manual no autoriza ejecutarlo.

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

| Facultad resumida | Administrador | Gerente | Líder | Colaborador |
| --- | --- | --- | --- | --- |
| Configuración, personas, proveedores | Global, excepcional y auditada | No | No | No |
| Crear/gestionar planes y objetivos | Global | Global | Consulta dentro de su alcance | Solo contexto mínimo en sus tareas |
| Crear/reasignar/programar tareas | Global | Consulta global | Su departamento | No crea ni reasigna tareas |
| Documentar pasos de subtareas (0017) | Crear y editar | Solo consulta | Crear y editar en su departamento | Puede documentar al crear bajo su tarea asignada; no edita pasos existentes |
| Mover etapa y adjuntar evidencia | Global | Solo consulta | Su departamento | Solo sus tareas asignadas |
| Completar subtarea existente | Global | Solo consulta | Su departamento | Solo sus tareas asignadas |
| Solicitar/cancelar cambio de compromiso | Global | Global | Solicita en su departamento y cancela las propias pendientes | No |
| Aprobar/rechazar/cambiar compromiso | Global | Global | No | No |
| Kanban/Timeline/historial | Global | Global | Su departamento | Solo asignadas, sin totales de otros |
| Analítica/exportación | Global | Global | Su departamento | No |
| Crear/finalizar evaluaciones | Global | Global | Solo consulta de finales propias | No |

En el detalle de la tarea, la descripción precede a la tabla de subtareas. El ojo **Ver detalles** abre los pasos y fechas de la fila seleccionada sin cambiar el avance. Para editar, padre e hija deben seguir abiertos. Consulte el [manual de formularios](MANUAL-FORMULARIOS-OCOTE.md#subtareas-crear-titulo-fechas-y-completar).

Ver un botón o conocer el identificador de una tarea no concede permisos. El servidor comprueba el rol y qué información pertenece a cada usuario. Para soporte, los códigos de rol son `admin`, `gerente`, `lider` y `colaborador`;404 significa que el recurso no existe o no es accesible, y403 que la acción no está permitida. Los identificadores internos siguen existiendo, pero el usuario ve nombres legibles.

### 3.5. Respaldo y soporte

**Un respaldo completo no es solo una copia de la base.** Debe incluir también evidencias/adjuntos, configuración, estado de instalación, material autorizado para recuperar las claves, certificados del servidor, paquete firmado y registros de actualización. Guardar una copia cifrada fuera del equipo y asignar titular y suplente que sepan recuperarla. No copiar la carpeta de PostgreSQL mientras funciona como sustituto de un respaldo consistente.

Windows liga ciertas claves al usuario/equipo (DPAPI). Copiar esos archivos a otra PC no garantiza que puedan abrirse: TI debe probar la recuperación y la protección de las claves en el equipo nuevo. No usar claves ni datos del desarrollador o de otro cliente. Conservar historia de negocio; una política de retención no concede permiso para borrarla.

Los objetivos documentados son perder **como máximo24 horas de trabajo** y recuperar el servicio en **hasta4 horas**, pero **no son una garantía comercial ni un SLA**. Se tienen que medir recuperando una copia en un destino de prueba y comprobando datos, archivos, permisos y funcionamiento. Tener una tarea diaria o una huella correcta no demuestra recuperación. El programa de respaldos y la custodia fuera del equipo todavía necesitan aprobación y pruebas reales.

| Caso | Qué revisar y qué no hacer |
| --- | --- |
| Cierre seguro pendiente de PostgreSQL | Revisar `launcher.log` y `<state>\desktop-runtime.log`; esperar/reintentar el cierre explícito. Se verifica propiedad PID/instante/directorio/puerto/imagen antes de `pg_ctl ... -m fast -w`. Nunca forzar PG, terminar procesos ajenos ni borrar `postmaster.pid` manualmente. Un residual requiere diagnóstico y autorización específica. |
| `409` | Conflicto de versión/estado/regla. Conservar datos del formulario; descartar y recargar explícitamente antes de reenviar. No sobreescribir ni hacer retry automático. |
| `503` | Servicio, configuración, raíz, validador o dependencia no disponibles; no es prueba de destino nuevo. Revisar configuración y log privado con responsable. No bajar permisos ni cambiar a modo sin antivirus automáticamente. |
| `PROVIDER_UNAVAILABLE_OR_UNSAFE` | Revisar proveedor aprobado, host/IP, CA/hostname/vigencia, permiso de destino privado, conectividad y prueba de la revisión. No permitir redirects/HTTP/cualquier IP ni sustituir el error por éxito. |
| Certificado no confiable/expirado/SAN distinto | Comprobar origen exacto y CA/llave/cadena/vigencia con TI. Desktop solicita solo CurrentUser y consentimiento. No desactivar validación ni bajar Secure; TLS parcial/expirado no se regenera silenciosamente. |
| Archivos no disponibles | Verificar carpeta privada, permisos, mismo usuario Windows, Guardar → Probar → Activar y validador activo; después permisos/estado de la tarea. No publicar la carpeta ni mover objetos sin procedimiento. |
| Estado parcial o mantenimiento | Conservar estado/markers/recibos y pedir recuperación. No borrar `state`, regenerar claves, repetir Setup ni quitar manualmente maintenance. |
| Setup Web no abre | Revisar `C:\OCOTE\logs\setup.log`, requisitos Python/verificador, certificados y estado previo. No borrar datos ni repetir el asistente sobre una instalación existente. |
| “Configuración incompleta” | Revisar los cuatro parámetros, los cinco horizontes, prioridad normal y caminos del grafo a terminal; recargar el diagnóstico. No inventar transiciones ni cambiar grants. |

Compartir solo código seguro, referencia de solicitud/instancia y un extracto saneado por canal aprobado. No enviar perfiles, cookies, tokens, contrasenas, claves, DSN, cuerpos completos ni logs privados sin revisión. El código de emparejamiento no es dato de soporte para copiar a chats.

---

## BLOQUE 4: CONTINUIDAD TECNICA Y RELEVO

### 4.1. Retomar en otra máquina

Requisitos del desarrollador: Git/Git Bash, **Python3.13.12 de64 bits**, Node/npm compatibles con Angular21 y Chrome para pruebas. PostgreSQL18 e Inno7 se preparan únicamente para las operaciones autorizadas que los necesitan. Referencia de entorno: Node22.21.1/npm10.9.4; Angular core21.2.26/CLI21.2.31/TypeScript5.9.3. Las versiones aprobadas de bibliotecas se conservan en los archivos de dependencias; no se eligen otras automáticamente. El Python incluido para cliente es un insumo separado del entorno del desarrollador.

No clonar una `.venv`, `node_modules`, cluster activo, `.env` o DPAPI ajeno como método de instalación. El clon no incluye automáticamente los wrappers externos, claves de firma ni sus permisos. Obtener el URL/canal del repositorio autorizado; no inventar uno.

Desde la raíz `ocoteApp`, Git Bash, en un clon nuevo y después de revisar los locks:

```bash
git branch --show-current
git status --short
py -3.13 -I -c "import struct,sys; assert sys.version_info[:3]==(3,13,12) and struct.calcsize('P')==8"
py -3.13 -m venv backend/.venv
backend/.venv/Scripts/python -m pip install --only-binary=:all: --require-hashes -r backend/requirements.lock
backend/.venv/Scripts/python -m pip check
npm ci
```

Crear `.venv` solo si no existe; no sobrescribir un entorno vigente. El comando inicial comprueba la versión exacta y los64 bits. El lock actual se preparó para Windows313: no demuestra compatibilidad en Linux/nube. Para instalar sin Internet, añadir `--no-index --find-links` con la carpeta313 aprobada. No regenerar versiones ni usar `npm update`/`pip install -U` para resolver un conflicto.

**Detalle solo para mantenimiento de dependencias:** se conservaron60 versiones. `pip-tools7.5.2` no funciona directamente con `pip26.3`; el lock se generó en un entorno temporal3.13.12 con pip25.3 y restricciones de las versiones originales. Para regenerarlo bajo autorización, reproducir ese compilador aislado y los hashes; no cambiar versiones ni parchear bibliotecas para hacer que arranque. [Acta33](docs/03-estado-actual-y-roadmap.md#33-migracion-controlada-a-python31312-2026-12-01) conserva los detalles.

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

**Cómo se organiza, en palabras sencillas:** Angular21 dibuja las pantallas; el servidor Python3.13.12 aplica permisos y reglas; PostgreSQL18 guarda los datos; la capa desktop abre la misma aplicación en una ventana propia. No hay una segunda aplicación con datos diferentes para escritorio. Para el relevo técnico: FastAPI/Pydanticv2/SQLAlchemy2/psycopg3/Alembic, Material/CDK, ECharts y vis-timeline. Node se usa para construir, no para operar el paquete cliente.

**Sesiones y permisos:** el navegador conserva el acceso temporal en memoria y usa una cookie protegida para renovar la sesión. Las pestañas coordinan el acceso; si esa coordinación falta, se bloquea. El servidor comprueba rol y departamento/tareas autorizadas, aunque el usuario conozca una dirección o identificador. No guardar accesos en archivos ni bajar la protección HTTPS para solucionar un error.

**Secretos y base:** la bóveda cifra credenciales y no las devuelve al consultar configuración. Windows protege su clave con DPAPI, ligado al usuario y a la instalación. Esa clave es distinta de la que firma las entregas. `ocote_runtime` opera; `ocote_migrador` actualiza bajo autorización. No se utiliza el superusuario para el trabajo diario. Una base externa exige certificado y nombre del servidor verificados.

### 4.3. Reglas que el relevo no debe romper

1. **Detenerse ante dudas:** un error de permisos, certificado, antivirus, versión o identidad no se resuelve quitando protección. Una base que no responde no se considera vacía.
2. **No inventar datos:** usuarios, catálogos, calendarios, módulos y proveedores se configuran con decisiones reales; no añadir ejemplos al cliente automáticamente.
3. **Conservar historia:** no borrar fechas originales, auditoría, decisiones, cierres ni evaluaciones finales; tampoco cambiar fechas de tareas hijas automáticamente.
4. **Respetar permisos y conflictos:** nombres visibles en español no reemplazan identificadores internos. El servidor comprueba rol, alcance y versión; un409 exige conservar, descartar/recargar y decidir, no sobrescribir.
5. **Actualizar la base de forma controlada:** usar una nueva revisión aprobada y probarla en una copia aislada. No cambiar revisiones publicadas, crear tablas por fuera del proceso ni marcar como aplicado lo que no se ejecutó. Prohibidos `create_all`, DDL manual y `stamp head`.
6. **Respetar archivos protegidos:** revisiones0001-0012, herramientas históricas, `scripts/`, logos y versiones de bibliotecas requieren sus autorizaciones. No publicar datos/secretos ni deshacer cambios de otra persona para limpiar Git.
7. **Respetar Windows:** no usar PowerShell para eludir la política. Las carpetas privadas deben serlo desde su creación; no cambiar permisos de carpetas ajenas.
8. **No exponer secretos:** contraseñas, tokens, conexiones y claves no van por chat, argumentos, archivos de tareas ni logs. Solo el operador los introduce en la entrada privada aprobada.
9. **Cerrar solo lo propio:** comprobar a quién pertenece cada proceso y pedir un cierre normal. Nunca forzar PostgreSQL, borrar su archivo PID ni apagar un servicio que ya estaba funcionando.
10. **No confundir prueba con entrega:** Web y desktop usan la misma aplicación verificada. Unas pruebas verdes no aprueban distribución, piloto ni producción; las excepciones no se renuevan automáticamente.

### 4.4. Pruebas: referencia para el responsable técnico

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

La rama inspeccionada es `feature/desktop-app`, commit `d6ff811`, que registra la migración313. No se da por aprobada una fusión a `master`, una publicación o una instalación cliente. La relación entre ramas se vuelve a consultar antes de publicar; no se conserva como hecho vigente el conteo de commits del manual anterior.

| Superficie | Estado documentado |
| --- | --- |
| Punto1 | Evidencias privadas por instancia, DACL desde creación, preparación idempotente/metadata/prellenado; Guardar → Probar → Activar y migración de objetos preservados. |
| Punto2 | Cierre visible/estados/IPC y PG propio observado desde arranque y prepare; no force-kill ni PID borrado. |
| Punto3 | Código de bootstrap/instalador offline/Wizard integrado implementado; requiere insumos aprobados y piloto. No hay nuevo EXE autocontenido acreditado. |
| Orientación | `FormNoteComponent` y `FieldHelpComponent` en formularios, tokens OCOTE, ayudas sin submit, foco/contraste probados localmente. |
| Punto4 | Implementado y validado localmente según acta32: español/nombres, soporte secundario y campos backend de lectura aditivos. No es pendiente de reprogramación. |
| Python313 | Migración completada: entorno3.13.12,60 versiones conservadas, scripts y componentes offline separados de312. |
| Componentes offline | Python3.13.12/Tcl-Tk8.6.15,60 bibliotecas y licencias/inventarios preparados para piloto. Falta aprobación de distribución comercial. |
| Entrega Web | Scripts maestros reemplazados por el verificador nuevo; versiones en carpetas separadas. Las copias312 antiguas no se actualizan por sí solas. |
| Código de esquema | Head `20261130_0012`, compatible para upgrade desde0011 o no-op0012. |
| Base origen | Último inventario documentado0011/72 tablas/12 releases terminales; no se consultó ni actualizó para este manual y no se afirma salud actual. |
| Pruebas locales más recientes, acta33 | Backend863 aprobadas/109 omitidas/13 advertencias;82 pruebas desktop incluidas. Ruff backend y dependencias correctos; sintaxis externa y runtime313 verificados. No repetidos al editar este manual. |
| Pruebas de pantallas, acta32 | Angular252/252 y construcción de producción aprobadas antes de la migración. No se repitieron aquí ni acreditan instalación cliente. |

Pendientes reales antes de una entrega oficial:

1. **Proveedor:** aprobar procedencia, distribución y licencias de los componentes313 ya preparados; decidir tratamiento de avisos de seguridad. No repetir su preparación ni alterar versiones sin una razón y autorización nuevas.
2. **Responsable de entrega:** elegir una versión inédita y generar un ZIP firmado313 con las mejoras actuales. Los rc1/rc2 anteriores no se renombran ni se presentan como313.
3. **Desarrollador y operador:** autorizar y probar instalación/actualización0012, repetición sin cambios y conservación de datos en un destino aislado. Para migrar una instalación312 existente, aprobar también el paso de intérprete/verificador a313.
4. **Responsable de escritorio:** compilar el EXE nuevo, aplicar firma Windows cuando la política lo requiera y calcular la huella final. No ejecutado por actualizar este manual.
5. **Operador del piloto:** probar en PC limpia sin Python/Internet; comprobar asistente, consentimiento HTTPS, evidencias, nombres en español, cierre/reapertura y recuperación, incluidos intentos interrumpidos.
6. **TI y custodios:** probar Web, antivirus y los servicios externos contratados; disponer supervisor, respaldo fuera del equipo, suplente capacitado y restauración real. Acordar capacidad según usuarios/datos; no vender mínimos inventados.
7. **Titular del proyecto:** aprobar aceptación y publicación; revisar ramas, fusionar cuando corresponda y publicar versión/archivos correctos. `--tag` solo envía una etiqueta: no fusiona ni publica los archivos automáticamente.

Las excepciones históricas con vencimiento2026-12-24 no se renuevan por este documento ni autorizan productivo. No presentar ausencia de suplente, un certificado autofirmado o vulnerabilidades conocidas como resueltos por generar un SBOM.

---

## BLOQUE 5: HOJA RAPIDA DE REFERENCIA

**No es una macro para ejecutar completa.** Las filas que cambian estado requieren la autorización, identidad, compatibilidad y precondiciones descritas arriba. Los marcadores no son credenciales o rutas reales.

| Quiero hacer X | Me posiciono en Y | Terminal | Comando Z | Resultado W |
| --- | --- | --- | --- | --- |
| Ver rama/cambios | `ocoteApp` | Git Bash | `git branch --show-current` y `git status --short -- .` | Estado local de Git; no conecta BD. |
| Preparar Python en clon nuevo | `ocoteApp` | Git Bash | Comprobar versión exacta y ejecutar el bloque de4.1 con `py -3.13` y `--only-binary=:all: --require-hashes` | Entorno3.13.12 de64 bits; no repetir sobre uno existente. |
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
| Preparar entrega Web | `ocoteApp`, Git limpio | Git Bash | `bash packaging/build-web.sh v1.2.0-rc3`, con versión nueva y autorización | Seis archivos en `~/OCOTE-Releases/v1.2.0-rc3/web/`; todavía requiere piloto/aprobación. |
| Empaquetar Web directamente | `ocoteApp` | Git Bash | Alternativa avanzada de2.2; verificar clave del comando Web y generar huellas | ZIP, firma, pública, comando Web y huellas; no usar además del generador sobre la misma salida. |
| Preparar desktop offline | `ocoteApp` | Git Bash | Comando completo de2.3 de `prepare_payload.py` | Payload externo nuevo, inventario/SBOM/ancla; exige insumos aprobados. |
| Compilar desktop | `ocoteApp`, Git limpio | Git Bash | `bash packaging/build-desktop.sh v1.2.0-rc3`, con insumos/versión aprobados; alternativa Inno en2.3 | EXE y huella en `~/OCOTE-Releases/v1.2.0-rc3/desktop/`; no instala ni ejecuta el EXE. |
| Comprobar EXE recibido | Carpeta del EXE | `cmd` | `certutil -hashfile OCOTE-Setup.exe SHA256` | Comparación con huella confiable, sin PowerShell. |
| Instalar desktop nuevo | Carpeta del EXE aprobado | Explorador Windows | Doble clic `OCOTE-Setup.exe`, después icono OCOTE | Bootstrap/Wizard humano y estado privado, no una base existente reinicializada. |
| Instalar Web | Carpeta con los seis archivos recibidos | `cmd` | `ocote-web-instalar.cmd instalar` | Verifica firma/Python antes de preparar la aplicación; necesita requisitos de TI y autorización. |
| Generar plantillas Web | Carpeta de entrega compatible | `cmd` | `ocote-web-instalar.cmd plantillas` | Carpeta nueva dentro de `C:\OCOTE\plantillas`; TI debe revisar e instalar las tareas. |
| Solicitar actualización Web | Carpeta de entrega nueva | `cmd` | `ocote-web-instalar.cmd actualizar` | Prepara versión nueva y proceso de2.4; exige procesos detenidos y ventana aprobada. |
| Reabrir tras actualización válida | Carpeta de entrega correcta | `cmd` | `ocote-web-instalar.cmd reabrir` | Con API nueva en mantenimiento, comprueba resultado, HTTPS e identidad antes de permitir trabajo. |
| Revisar whitespace | `ocoteApp` | Git Bash | `git diff --check` | Diagnóstico de cambios versionados; no valida por sí solo un archivo nuevo sin seguimiento. |
| Revisar cambios del manual | `ocoteApp` | Git Bash | `git status --short -- .` y `git diff -- MANUAL-MAESTRO-OCOTE.md` | Solo se edita este documento; puede aparecer modificado, sin seguimiento o no aparecer si Git lo excluye. No cambiar exclusiones automáticamente. |

### Cierre documental

**En resumen:** Python313 y los componentes de prueba están preparados; la entrega firmada313, el EXE nuevo, el piloto y la aprobación del cliente siguen siendo pasos separados. Esta actualización solo cambia el manual: no instaló, compiló, firmó, publicó ni conectó una base de datos.

Antes de operar, el responsable confirma versión, bibliotecas, firma, permisos, cuenta Windows y procedimiento aplicable. Si hay un error o una contradicción, conserva datos y registros y pide la decisión correspondiente. No inventa contraseñas, personas, rutas ni opciones para continuar.