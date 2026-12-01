# OCOTE Escritorio Para Windows

Lanzador aditivo para el mismo paquete OCOTE web/in-house. No hay un segundo frontend ni backend: se sirve el Angular de produccion y se reutiliza `tools.delivery runtime` del ZIP firmado. El codigo de escritorio vive en esta carpeta; la unica prueba externa nueva es [test_desktop_launcher.py](../backend/tests/test_desktop_launcher.py).

## Alcance Y Requisitos

- Windows x64, Python 3.12 con tkinter y pythonw.exe; Microsoft Edge o Google Chrome instalados y registrados en Windows.
- Para Local: una instalacion **ya preparada y sellada**, Python 3.12 con las dependencias del runtime instaladas por hashes, ZIP/SIG/publica aprobados, arbol extraido exacto, estado privado y TLS confiable. No usar el checkout de desarrollo ni su cluster.
- Para Servidor: solamente la direccion HTTPS aprobada; no necesita Python de backend, ZIP ni PostgreSQL locales. El lanzador sigue necesitando Python/tkinter del sistema.
- No Electron, paquetes Node, librerias de GUI externas ni cambios a los locks. El lanzador usa biblioteca estandar; el host Local usa cryptography/uvicorn y los modulos del paquete **ya instalados**.
- La ventana es Edge/Chrome en modo App, sin pestanas ni barra de direccion. No es un motor WebView2 embebido y conserva los controles de seguridad del navegador. La sesion usa perfil exclusivo de escritorio.
- Este incremento no aplica0012, no instala ni inicializa PostgreSQL, no crea administradores y no homologa un cliente. Resolver primero cualquier migracion pendiente mediante el protocolo existente.

La ejecucion silenciosa aplica al lanzamiento y cierre de la aplicacion. La preparacion inicial del host, dependencias, certificados y estado sigue siendo tarea del responsable autorizado; no se ocultan prompts del instalador existente para fingir que el setup termino.

## Archivos

| Archivo | Responsabilidad |
| --- | --- |
| [ocote_desktop.pyw](ocote_desktop.pyw) | Entrada de doble clic con pythonw y dialogo nativo ante fallo inicial. |
| [launcher.py](launcher.py) | Configuracion, splash Tk, puerto/salud, navegador App, mutex/IPC y cierre del host propio. |
| [runtime_host.py](runtime_host.py) | Verificacion Ed25519/arbol antes de importar el paquete, identidad sellada y cierre cooperativo de Uvicorn/PG propios. |
| [assets/ocote.ico](assets/ocote.ico) | Icono derivado del logo oficial, sin modificar public/logos. |
| [installer/prepare_payload.py](installer/prepare_payload.py) | Verifica el mismo ZIP del canal web y prepara su contenido para Inno; no ejecuta instalacion de cliente. |
| [installer/build_icon.py](installer/build_icon.py) | Deriva ICO usando Pillow ya presente en el entorno de build; el launcher no depende de Pillow. |
| [installer/ocote-desktop.iss](installer/ocote-desktop.iss) | Plantilla Inno Setup con accesos OCOTE en Escritorio y Menu Inicio del usuario. |

## Configuracion Del Usuario

Se guarda en `%LOCALAPPDATA%\OCOTE\desktop-config.json`. Los logs, metadatos de instancia y perfil del navegador van en `%LOCALAPPDATA%\OCOTE\desktop\`, con permisos restringidos a la identidad del usuario. No contiene contrasenas, tokens de sesion ni comandos libres.

Al abrir sin configuracion aparece un formulario. Tambien se puede abrir mediante el acceso **Configurar OCOTE**, o con el Python del sistema:

```bat
pythonw.exe desktop\ocote_desktop.pyw --configure
```

No ejecutar ese comando desde una carpeta que no contenga desktop; el acceso directo instalado ya fija su ubicacion. Cerrar primero la ventana OCOTE existente para cambiar configuracion. Una segunda ejecucion enfoca la instancia actual en lugar de iniciar otra API.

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

Ejemplo de estructura; **reemplazar todas las rutas** por la instalacion autorizada:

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

La CA del ejemplo debe validar la cadena HTTPS del runtime. El navegador tambien debe confiar en esa cadena por el procedimiento corporativo; configurar ca_file no instala confianza en Windows. No hay ignore-certificate-errors, excepcion TLS global, downgrade HTTP ni regeneracion de certificados automatica.

No situar el arbol de release dentro de un repositorio Git. Se comprueba la firma y el SHA del ZIP/manifest y de cada archivo extraido antes de importar codigo del paquete. La publica debe estar aprobada por canal independiente; cambiarla junto al ZIP no establece confianza. El launcher/installer tambien requiere procedencia aprobada: la firma del ZIP no firma magicamente los archivos de desktop o el EXE de Inno.

## Arranque, Instancia Unica Y Cierre

1. El acceso **OCOTE** ejecuta pythonw.exe y la entrada .pyw, no cmd, Bash ni PowerShell.
2. Un mutex por perfil Windows y un canal loopback autenticado con secreto efimero evitan dos lanzadores. El secreto permanece en archivo privado y no es una credencial de la API.
3. En Local, un puerto abierto solo se reutiliza si live devuelve200/alive y el host confirma ready autenticado, instancia y manifest del paquete sellado. Otro servicio, TLS invalido o identidad diferente se rechazan sin detenerlo.
4. Si el puerto esta libre, se inicia el host con CREATE_NO_WINDOW, sin variables PG/PYTHON heredadas. Las utilidades nativas hijas tambien quedan ocultas solo en ese proceso de escritorio. Se espera live200 y ready con identidad antes de abrir la ventana App.
5. Se usa un perfil exclusivo del navegador, sin extensiones, primera ejecucion ni proceso de fondo solicitados por el launcher. La ventana muestra exactamente la interfaz Angular del paquete instalado. Los avisos TLS o de politica del navegador no se ocultan ni se eluden.
6. Al cerrar la ventana, se solicita cierre al navegador propio y se envia STOP por stdin al host propio. Uvicorn usa should_exit para ejecutar su cierre normal. EOF del canal tambien solicita cierre si el padre desaparece.
7. El host registra si ensure_started realmente inicio PostgreSQL. Solo en ese caso y tras verificar PID/directorio/puerto/ejecutable iguales ejecuta pg_ctl stop -m fast -w. Un cluster preexistente no se detiene; no se borra postmaster.pid y no se fuerza TerminateProcess sobre PostgreSQL.
8. Si el cierre seguro excede el presupuesto, se informa y se deja el proceso para diagnostico; no se garantiza cierre instantaneo ni se mata la base para que desaparezca una ventana.

**Uso compartido:** un runtime que ya estaba funcionando se mantiene al cerrar desktop. Para un servidor compartido o con tareas ajenas, preferir Remote o un runtime Local arrancado por su supervisor aprobado. El runtime que desktop inicia se considera dedicado a esa sesion; no usarlo como servicio compartido persistente y esperar que permanezca despues de cerrar la ventana.

Un corte de energia, fallo del SO o terminacion forzada de procesos no permite prometer ausencia absoluta de archivos PID. Ante un PID residual, seguir el diagnostico/aprobacion del runbook, nunca borrar el archivo automaticamente. El cliente de escritorio no incorpora un mecanismo de recuperacion destructiva.

## Mismo Codigo Y Actualizaciones

La ventana no lee src ni ejecuta ng serve. Consume el frontend ya construido del mismo ZIP de tools.delivery package que el canal web. Una correccion futura se implementa una sola vez en backend/src, se valida y se construye/firma una nueva entrega para ambos canales.

Eso **no significa autoactualizar desde Git** ni aplicar migraciones al abrir el icono. Actualizar con tools.delivery y la ventana aprobada de mantenimiento/backup/restore/reopen. Si cambia el directorio de release, actualizar las rutas de desktop-config conservando state/identidad/CA/llaves. No reutilizar un paquete antiguo renombrado.

No se agrego PWA en esta implementacion: requeriria tocar la presentacion/configuracion web fuera de desktop. No se instalo service worker ni soporte offline y no se promete instalabilidad PWA por tener modo App. La arquitectura y build web permanecen intactos.

## Preparar Y Compilar OCOTE-Setup.exe

Requiere un equipo de release aprobado con Inno Setup6 compatible y Python3.12 del entorno de build. No se instala Inno por estos comandos. La plantilla se mantiene separada del empaquetador existente, que no incorpora desktop automaticamente.

1. Construir y firmar el ZIP exactamente como para web, con gates/recibo Architect y PostgreSQL portable opt-in si se ofrece Local. Mantener ZIP, SIG, publica y CMD de la misma version fuera del repo. Aprobacion de proveedor, licencias y riesgo sigue vigente.
2. Desde la raiz ocoteApp, preparar el payload verificado en una salida nueva:

```bash
backend/.venv/Scripts/python desktop/installer/prepare_payload.py \
  --artifact "C:/OCOTE-Releases/v1.2.0/ocote-v1.2.0.zip" \
  --signature "C:/OCOTE-Releases/v1.2.0/ocote-v1.2.0.zip.sig" \
  --public-key "C:/OCOTE-Trust/ocote-release-public.pem" \
  --output desktop/build/payload
backend/.venv/Scripts/python desktop/installer/build_icon.py
```

No sobreescribir un intento de payload existente: revisarlo y usar otra salida nueva. La plantilla presupone desktop/build/payload; si el build aprobado usa otra salida, ajustar la plantilla de ese build antes de compilar. El generador del icono solo lee public/logos/ocote-icon.png y escribe desktop/assets/ocote.ico.

3. Compilar con las rutas reales y la publica aprobada. Ejemplo Git Bash; la opcion MSYS evita convertir las banderas /D en rutas:

```bash
ISCC='C:/Program Files (x86)/Inno Setup 6/ISCC.exe'
MSYS_NO_PATHCONV=1 "$ISCC" \
  /DDesktopVersion=1.2.0 \
  '/DReleaseZip=C:/OCOTE-Releases/v1.2.0/ocote-v1.2.0.zip' \
  '/DReleaseSignature=C:/OCOTE-Releases/v1.2.0/ocote-v1.2.0.zip.sig' \
  '/DReleasePublicKey=C:/OCOTE-Trust/ocote-release-public.pem' \
  '/DClientLauncher=C:/OCOTE-Releases/ocote-cliente.cmd' \
  desktop/installer/ocote-desktop.iss
```

4. El resultado previsto es desktop/dist/OCOTE-Setup.exe. El instalador copia desktop, el payload web **sin cambiarlo** y los cuatro archivos de entrega; crea accesos del usuario en Escritorio/Menu Inicio y ofrece la configuracion. No ejecuta ocote-cliente.cmd en secreto ni migra/inicializa el cluster.
5. Python/tkinter del sistema debe estar instalado y registrado, y Local requiere el entorno con dependencias y estado sellado preparado por el procedimiento existente. La plantilla no incluye Python, wheels, instalacion ClamAV/Defender o bootstrap de cliente. Remote puede configurarse sin esos componentes Local.
6. Aprobar la procedencia/firma Authenticode del EXE por el proceso de la empresa y comprobar instalacion/desinstalacion, acceso doble clic, certificados, cierres y reinicio en host limpio. La firma Ed25519 del ZIP no firma el instalador. No publicar un EXE sin esos gates.

La desinstalacion no declara seguro borrar state, evidencias, llaves o backups externos. No cambiar el runtime de una empresa activa mediante el instalador de escritorio como sustituto del actualizador controlado.

## Pruebas Y Limites

```bash
env -u PGPASSWORD OCOTE_RUN_PG_TESTS=0 PYTHONPATH=backend \
  backend/.venv/Scripts/python -m pytest -q backend/tests/test_desktop_launcher.py
backend/.venv/Scripts/python -m ruff check --config backend/pyproject.toml desktop
```

Las pruebas usan paquetes/llaves sinteticos, sockets, procesos, ventanas y PostgreSQL simulados; no abren GUI, no levantan PG y no tocan datos del desarrollador. Cubren Local/Remote, HTTPS, puerto ocupado/reutilizado, firma/tampering, instancia secundaria, ocultacion de hijos y parada cooperativa/identidad de PG.

Resultado del incremento2026-11-30:25 pruebas desktop aprobadas; PG0 completo791 aprobadas/109 omitidas/13 advertencias, Angular239/239 y Architect production success/434.15kB iniciales. Ruff backend y desktop con configuracion del backend/pip check aprobados. La prueba completa del instalador y de la ventana en host cliente permanece pendiente; estos conteos no la sustituyen.

El compilador Inno no estaba disponible durante la implementacion inicial: la plantilla no se presentara como EXE compilado ni instalacion certificada. Tampoco se verifico una ventana real Edge/Chrome con un host cliente en esta sesion. No equivale a PG1, SQL/migracion del origen o homologacion desktop por pasar PG0.

## Errores Y Soporte

| Situacion | Respuesta segura |
| --- | --- |
| Falta paquete/estado/Python del runtime | Preparar la instalacion y seleccionar rutas correctas; no ejecutar setup automaticamente sobre datos existentes. |
| Puerto ocupado o identidad distinta | No se mata el listener. Elegir la instalacion/origen aprobado o usar Remote al servicio correcto. |
| Error TLS | Preparar CA/certificado valido y origen sellado coincidente; no saltar validacion ni alterar AUTH_ORIGIN. |
| Desktop ya abierto | El segundo acceso solicita foco; no crea otra API. Si esta cerrando, esperar antes de reintentar. |
| PID PostgreSQL cambio | Se rechaza stop; conservar datos/PID/log y pedir diagnostico aprobado. |
| Cierre pendiente | No forzar ni borrar PID. Revisar launcher.log y el estado del runtime con soporte. |
| No aparece ventana App | Comprobar Edge/Chrome y cerrar una ventana OCOTE anterior del mismo perfil; no reutilizar el perfil del navegador personal. |

Los dialogos muestran codigo/circunstancia y ruta de log privado, nunca contrasenas o DSN. No compartir logs/perfiles completos sin el canal aprobado. El log de runtime es el desktop-runtime.log del estado sellado con la rotacion fija del lanzador de entrega.