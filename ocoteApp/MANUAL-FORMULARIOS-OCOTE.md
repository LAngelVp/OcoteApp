# Manual Maestro de Modulos, Submodulos y Llenado de Formularios de OCOTE

Fecha de inspeccion: 3 de diciembre de 2026. Fuente: codigo del checkout operativo,
incluidos sus cambios locales existentes. Este manual describe pantallas y validaciones;
no certifica una instalacion productiva ni autoriza operaciones administrativas.

## Como usar este manual

Lea primero el mapa de puesta en marcha. Despues consulte el bloque correspondiente a su
responsabilidad. Un boton visible no sustituye los permisos y el alcance que comprueba el
servidor. Una funcion apagada o sin configuracion no se habilita por escribir su direccion.

Los ejemplos son ficticios. Los nombres de registros pueden usarse al practicar en un
entorno autorizado; seleccione los registros que haya creado, no copie un UUID inventado.
`ejemplo.local`, `192.0.2.10`, correos y rutas de ejemplo no identifican proveedores reales:
soporte debe sustituirlos por destinos previamente aprobados. Las expresiones
`[TU_CONTRASENA_ACTUAL]`, `[TU_CONTRASENA_NUEVA]` y `[CREDENCIAL_DEL_PROVEEDOR]` son
marcadores, nunca contrasenas que deba establecer literalmente.

**Reglas de lectura de las tablas:** Obligatorio significa necesario para esa operacion;
cuando depende de una opcion, se indica la condicion. Un limite de interfaz y otro de
servidor se muestran por separado si difieren. Los campos generados por OCOTE, como
versiones, referencias de solicitud o identidades de registros, no son inputs humanos.
Las opciones obtenidas de catalogos o permisos no son listas precargadas de ejemplo.

**Reglas compartidas de los modales:** Cancelar no guarda. Guardar procesa la accion
indicada, no activa automaticamente un proveedor. El Motivo habitual requiere 10 a 2000
caracteres, salvo que la tabla indique otro maximo. Los textos ordinarios se recortan en
los extremos; contrasenas y secretos conservan sus caracteres. Fechas civiles se capturan
como `AAAA-MM-DD`, con un dia existente, sin hora; los instantes indicados como UTC no
son fechas civiles. Los numeros enteros no admiten decimales. Un selector multiple necesita
selecciones, no un texto con comas, salvo que la pantalla solicite expresamente una lista
por lineas.

**Paginacion compartida:** los listados que muestran paginador usan este control de
consulta; no guarda ni modifica registros. Fuente: [paginador](src/app/shared/pager.ts).

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Filas por pagina | Selector compartido | Si como opcion de consulta | Cantidad visible por pagina. | 5/10/20/50, solo opciones habilitadas en page_sizes de configuracion. Cambiar vuelve a primera pagina; sin politica disponible UI ofrece 5, no garantiza consulta autorizada. | 10 si habilitado |

Primera pagina/Anterior/Siguiente son botones con flechas, solo disponibles segun cursor
y carga; no se escribe numero de pagina ni cursor. Los botones Mas tareas/evidencias/
eventos/revisiones de paneles especificos no agregan este selector si no esta implementado.
**Errores comunes:** 422 tamano/cursor, 503 politica ausente; paginar no cambia filtros,
scope, cohorte exportada ni permite recuperar datos no autorizados.

**Si falla una accion:** 422 indica campos o reglas no validos; 409 indica conflicto de
version/estado o una regla que impide el cambio; 401 exige autenticacion vigente y 403
indica permisos insuficientes; 404 tambien puede proteger un recurso fuera de su alcance.
503 puede significar configuracion, proveedor o instalacion no disponible. Lea el mensaje
concreto. Ante 409, el editor conserva los datos y bloquea Guardar: use Descartar cambios y
recargar, revise la version actual y abra de nuevo el formulario. No reenvie ciegamente ni
borre datos, configuracion o archivos internos para superar un bloqueo.

Fuentes generales: [rutas](src/app/app.routes.ts), [editor compartido](src/app/shared/editor.ts),
[ayudas de campos y formularios](src/app/shared/form-guidance.ts),
[esquemas comunes](backend/app/schemas/identity.py),
[instrucciones del repositorio](AGENTS.md) y [manual de entrega](MANUAL-MAESTRO-OCOTE.md).

## Mapa inicial y orden de desbloqueo

```mermaid
flowchart TD
	A[Setup Wizard: destino nuevo y primer administrador] --> B[Seguridad]
	B --> C[Cuatro parametros]
	C --> D[Prioridades y cinco horizontes]
	D --> E[Etapas y transiciones: grafo completo]
	E --> F[Modulos: habilitar solo los necesarios]
	F --> G[Salud y custodia: responsables y proveedores]
	G --> H[Departamentos y usuarios]
	H --> I[Planes: borrador y activacion]
	I --> J[Objetivos dentro del plan]
	J --> K[Tareas]
	G --> L[Guardar, probar y activar almacenamiento y validador]
	L --> M[Evidencias y etapas que exigen evidencia]
	K --> M
```

Este es el **orden de preparacion recomendado**, no una afirmacion de que todo exige
todos los proveedores. La configuracion operativa verifica los cuatro parametros, los
cinco codigos de horizonte, prioridad `normal` activa y grafo valido. La politica de
seguridad es necesaria para la operacion y la paginacion administrativa. Las funciones
opcionales requieren su interruptor; no existe un interruptor de Planes o Tareas.
Custodia no equivale a una recuperacion ensayada. El almacenamiento y un validador activo
son imprescindibles para aceptar evidencias, no para afirmar que toda tarea necesita
archivos. La alternativa Solo validacion estructural existe, pero requiere aceptacion
expresa del riesgo y **no es antivirus ni un reemplazo automatico cuando este falla**.

En Configuracion institucional hay cinco pestanas, no una pantalla adicional de
"Configuracion completa". El estado operativo se comprueba en el servidor; tener una
tabla de etapas poblada no demuestra que todas tengan camino hacia la terminal.

### Tabla maestra de los 29 interruptores

Solo Administrador configura estos interruptores con contrasena actual y motivo. La
ausencia de una fila equivale a no configurado, no a activo. Activar no crea catalogos,
cuentas, datos, servicios instalados ni proveedores. Desactivar conserva la historia y
puede impedir consultar las funciones asociadas; no borra sus registros.

| Nombre en pantalla | Codigo interno | Categoria | Para que sirve | Infraestructura externa | Cuando conviene activarlo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Subtareas | `subtasks` | Ejecucion | Dividir una tarea en actividades y medir su avance. | No. | Cuando se necesite registrar actividades completas/incompletas. |
| Solicitudes de cambio de fecha | `due_date_requests` | Ejecucion | Tramitar decisiones formales de compromiso. | No. | Antes de solicitar, cancelar o decidir cambios. |
| Tablero de tareas | `kanban` | Ejecucion | Mostrar tareas agrupadas por etapa. | No. | Con un flujo operativo valido. |
| Linea de tiempo | `timeline` | Ejecucion | Comparar inicios, compromisos y cierres. | No. | Cuando se use seguimiento por fechas. |
| Calendario laboral | `calendar` | Ejecucion | Calcular dias laborales y permitir calendarios personales. | No para calculos; cliente de calendario para consumir un feed. | Despues de configurar jornadas/festivos. |
| Dependencias | `dependencies` | Colaboracion | Relacionar cierres de tareas predecesoras y sucesoras. | No. | Cuando un cierre dependa de otras tareas. |
| Impedimentos | `impediments` | Colaboracion | Registrar y resolver obstaculos que bloquean el cierre. | No. | Antes de gestionar bloqueos explicitos. |
| Comentarios | `comments` | Colaboracion | Conversaciones y menciones en recursos autorizados. | No. | Cuando se necesiten hilos y menciones. |
| Etiquetas | `tags` | Colaboracion | Organizar recursos por etiquetas definidas. | No. | Tras crear etiquetas para el alcance correspondiente. |
| Campos personalizados | `custom_fields` | Colaboracion | Datos adicionales tipados y opciones. | No. | Tras definir campos y sus restricciones. |
| Plantillas | `templates` | Colaboracion | Estructuras reutilizables y versiones. | No. | Antes de preparar/instanciar estructuras autorizadas. |
| Repeticiones | `recurrence` | Colaboracion | Generar trabajo desde una version de plantilla. | Ejecutor/worker autorizado; no se instala por el interruptor. | Con plantillas publicadas y contexto operativo valido. |
| Busqueda | `search` | Colaboracion | Buscar recursos dentro del alcance del usuario. | No. | Para consultas del espacio de trabajo. |
| Vistas guardadas | `saved_views` | Colaboracion | Guardar criterios personales de consulta. | No. | Con Busqueda disponible. |
| Analitica | `analytics` | Analisis y evaluacion | Avance y puntualidad sin ranking de personas. | No. | Para Administrador/Gerente/Lider con datos autorizados. |
| Evaluaciones | `evaluations` | Analisis y evaluacion | Borradores y fotografias finales departamentales. | No. | Antes de evaluar periodos concluidos. |
| Exportaciones | `exports` | Analisis y evaluacion | Descargar cortes autorizados y acotados. | No. | Con limites y acceso a finales correspondientes. |
| Reportes ejecutivos | `executive_reports` | Analisis y evaluacion | Preparar reportes PDF/XLSX. | Boveda disponible y librerias incluidas; no storage de evidencias ni antivirus. | Con Evaluaciones/Exportaciones y boveda preparadas. |
| Notificaciones | `notifications` | Comunicaciones | Bandeja, preferencias y reglas de avisos. | Ejecutor de avisos para generacion; no correo por si solo. | Tras acordar reglas y destinatarios. |
| Avisos por correo | `email_notifications` | Comunicaciones | Enviar avisos por SMTP. | Servidor SMTP aprobado. | Con Notificaciones, Integraciones y conector probado/activo. |
| Mensajeria corporativa | `corporate_messaging` | Comunicaciones | Entregas Slack/Teams/Telegram. | Servicio corporativo aprobado. | Con Notificaciones, Integraciones y audiencia autorizada. |
| Calendarios personales | `calendar_feeds` | Comunicaciones | Suscripciones privadas iCalendar de recursos autorizados. | Cliente consumidor opcional; endpoint HTTPS accesible. | Junto con Calendario laboral, con custodia del enlace privado. |
| Integraciones | `integrations` | Integraciones | Conectores y servicios externos tipados. | Segun proveedor, red/TLS/credenciales aprobados. | Antes de configurar las funciones de conexion. |
| Vinculos con proyectos de desarrollo | `devops` | Integraciones | Vincular tareas a GitHub/GitLab sin sincronizacion general. | GitHub/GitLab aprobado. | Con Integraciones y repositorios/conector probados. |
| Avisos externos | `outgoing_webhooks` | Integraciones | Entregar eventos firmados a destinos aprobados. | Destino HTTPS y worker de entrega. | Con Integraciones, suscripcion y receptor autorizados. |
| Importaciones | `imports` | Integraciones | Simular y confirmar lotes CSV/XLSX. | Validador activo y boveda; staging cifrado en BD, no storage de evidencias. | Con limites, catalogos y contexto operativo preparados. |
| Acceso institucional | `sso` | Seguridad y administracion | Autenticar por OIDC/SAML/LDAP. | Proveedor institucional, TLS y administrador local de emergencia. | Con Integraciones y prueba real del acceso/revocacion. |
| Claves de servicio | `api_keys` | Seguridad y administracion | Credenciales tecnicas con acciones y departamentos limitados. | Servicio consumidor aprobado; no cuenta humana. | Con Integraciones y actor/titular activos. |
| Operaciones avanzadas | `advanced_operations` | Seguridad y administracion | Salud, respaldos y conservacion. | Agente autorizado y recuperacion supervisada. | Tras configurar custodia y capacidades operativas. |

Fuente del catalogo: [MODULES](backend/app/schemas/enterprise.py) y
[nombres/categorias de pantalla](src/app/shared/presentation.ts).

### Indice de bloques

- [Bloque 0: instalacion, acceso y cuenta](#bloque-0-instalacion-acceso-y-cuenta-personal).
- [Bloque 1: catalogos, flujo y organizacion](#bloque-1-catalogos-flujo-y-organizacion).
- [Bloque 2: configuracion, custodia e integraciones](#bloque-2-configuracion-custodia-colaboracion-e-integraciones).
- [Bloque 3: planificacion y seguimiento](#bloque-3-planificacion-ejecucion-y-seguimiento).
- [Bloque 4: medicion, reportes e importacion](#bloque-4-medicion-reportes-e-importacion).

## Bloque 0: Instalacion, acceso y cuenta personal

### 1. Asistente de instalacion: /instalacion

#### Emparejar equipo

**Para que sirve:** autorizar temporalmente el asistente de este equipo sin usar una cuenta
de usuario. **Acceso y requisitos:** operador que prepara una instalacion nueva, paquete
verificado, estado privado nuevo, HTTPS/origen exacto y acceso loopback; no feature flag.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Capacidad de instalacion | Contrasena/codigo oculto | Si | Emparejar el equipo autorizado. | Copia exacta, sin espacios agregados; codigo de un uso generado con 32 bytes aleatorios, representacion URL-safe de 43 caracteres; vigencia 15 minutos. No es una contrasena personal. | `[CODIGO_TEMPORAL_MOSTRADO_EN_ESTE_EQUIPO]` |

**Ejemplo guiado:** abra OCOTE en el destino nuevo, copie el codigo mostrado por el host,
pulse Emparejar y continue con PostgreSQL. OCOTE sustituye el codigo por una capacidad de
sesion solo en memoria; no vuelva a copiarlo de un intento anterior.
**Errores comunes:** capacidad vencida/origen distinto: emparejamiento rechazado; estado
sellado, parcial o mantenimiento: no se puede convertir en instalacion nueva borrando
archivos. Solicite recuperacion al responsable.

#### PostgreSQL: Local portable

**Para que sirve:** crear un cluster privado nuevo para esta instalacion. **Acceso y
requisitos:** emparejamiento vigente, PostgreSQL portable incluido y puerto libre; no usar
el cluster del desarrollador ni una base existente. La validacion local no crea la cuenta.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Modalidad | Selector | Si | Elegir el destino. | Base de datos local (portable integrado) o Servidor externo / Nube. | Base de datos local (portable integrado) |
| Puerto | Numero entero | Si | Escucha del cluster nuevo. | 1 a 65535, sin decimales; debe estar libre. | `5432`, solo si esta libre |
| Base de datos | Texto de solo lectura | Fijo | Identificar el destino. | Exactamente `ocoteAppDatabase`; no editable. | `ocoteAppDatabase` |
| Carpeta de datos (estado privado) | Texto | Si | Ubicacion del cluster. | 1 a 500 caracteres tras recortar; sin controles; carpeta nueva dentro del estado privado, sin enlaces; comprobacion del servidor. | `postgres-data` |
| Contrasena postgres local | Contrasena | Si | Administracion SQL inicial. | 14 a 128 caracteres, al menos 3 clases de minusculas/mayusculas/digitos/simbolos; sin controles ASCII 0-31 ni 127. Espacios conservados. Diferente de runtime, migrador y administrador OCOTE. | `[CONTRASENA_POSTGRES_LOCAL_INDEPENDIENTE]` |
| Rol runtime | Texto de solo lectura | Fijo | Cuenta de trabajo normal. | Exactamente `ocote_runtime`; no superusuario. | `ocote_runtime` |
| Contrasena runtime | Contrasena | Si | Autenticar el uso normal. | 14 a 128 caracteres y 3 clases, sin controles; distinta de las otras contrasenas. | `[CONTRASENA_RUNTIME_INDEPENDIENTE]` |
| Rol migrador | Texto de solo lectura | Fijo | Preparar/actualizar estructura. | Exactamente `ocote_migrador`, separado de runtime. | `ocote_migrador` |
| Contrasena migrador | Contrasena | Si | Autenticar instalacion/actualizacion. | 14 a 128 caracteres y 3 clases, sin controles; distinta de las otras contrasenas. | `[CONTRASENA_MIGRADOR_INDEPENDIENTE]` |

**Ejemplo guiado:** seleccione Local, mantenga `postgres-data`, acuerde un puerto libre,
defina tres secretos independientes por un canal privado y pulse Validar instalacion local.
Solo despues prepare el primer administrador.
**Errores comunes:** portable ausente: no se habilita la validacion; directorio ocupado,
enlaces o puerto ocupado: corregir el destino, no borrar PID ni datos; contrasenas iguales
o insuficientes: 422. Local usa loopback interno, no el formulario de un host remoto.

#### PostgreSQL: Externa/Nube

**Para que sirve:** instalar en un servidor PostgreSQL previamente preparado por soporte.
**Acceso y requisitos:** capacidad vigente, destino nuevo/vacio, roles separados y
permisos/extensiones aprobados; TLS `verify-full`, CA publica y nombre de certificado.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Modalidad | Selector | Si | Seleccionar servidor preparado. | Servidor externo / Nube. | Servidor externo / Nube |
| Host PostgreSQL | Texto | Si | Nombre comprobado por el certificado. | 1 a 253 caracteres, ASCII letras/numeros/punto/guion/dos puntos; no literal IP. | `postgres.ejemplo.local` |
| IP aprobada | Texto | Si | Fijar el destino aprobado. | IPv4/IPv6 valida, no indeterminada ni multicast; debe coincidir con resolucion comprobada. | `192.0.2.10`, solo ilustrativa |
| Puerto | Numero entero | Si | Puerto del servidor. | 1 a 65535. | `5432` |
| Base de datos | Solo lectura | Fijo | Destino reservado. | `ocoteAppDatabase`. | `ocoteAppDatabase` |
| Rol runtime | Solo lectura | Fijo | Uso normal. | `ocote_runtime`. | `ocote_runtime` |
| Contrasena runtime | Contrasena | Si | Credencial entregada por soporte. | 1 a 1024 caracteres; espacios conservados; distinta de migrador y administrador OCOTE. | `[CONTRASENA_RUNTIME_APROBADA]` |
| Rol migrador | Solo lectura | Fijo | Instalacion. | `ocote_migrador`. | `ocote_migrador` |
| Contrasena migrador | Contrasena | Si | Credencial de preparacion. | 1 a 1024 caracteres; espacios conservados; distinta de runtime y administrador OCOTE. | `[CONTRASENA_MIGRADOR_APROBADA]` |
| Certificado CA PEM | Area de texto | Si | Verificar la cadena TLS. | Maximo 65536 caracteres; certificado publico PEM valido; nunca PRIVATE KEY. La interfaz comprueba presencia, el servidor verifica certificado/transporte. | `[CERTIFICADO_CA_PUBLICO_ENTREGADO_POR_SOPORTE]` |

**Ejemplo guiado:** capture el hostname, IP, puerto y secretos aprobados; pegue la CA
publica; pulse Probar conexion y permisos. Conserve la conexion probada sin editarla antes
de instalar: editarla invalida la prueba. La prueba prepara un identificador, no modifica
una base ajena para hacerla admisible.
**Errores comunes:** 409 por destino no vacio, roles/permisos incorrectos, IP cambiada o TLS
inadecuado; 503 por conexion/CA no verificable. No cambie `verify-full` por cifrado sin
verificacion ni use la cuenta de superusuario como runtime.

#### Primer administrador y confirmacion final

**Para que sirve:** registrar la primera identidad humana y cerrar irreversiblemente el
asistente. **Acceso y requisitos:** destino validado y nuevo; no hay una cuenta previa que
permita usar este asistente como alta adicional.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre completo | Texto | Si | Reconocer al administrador. | 1 a 120 caracteres tras recortar espacios; no exige solo letras. | `Ana Ejemplo` |
| Correo electronico | Texto con validacion de correo | Si | Identidad de acceso. | Maximo 254; usuario@dominio.con-punto, sin espacios ni otro @; se guarda en minusculas. | `ana@ejemplo.local` |
| Contrasena del administrador | Contrasena | Si | Acceso OCOTE inicial. | 12 a 128; espacios conservados; independiente de todos los secretos SQL. El esquema del bootstrap no exige composicion adicional. | `[TU_CONTRASENA_NUEVA]` |
| Confirmar contrasena | Contrasena | Si | Evitar error de escritura. | Igualdad exacta con la anterior; no es un campo enviado al servidor. | Repetir `[TU_CONTRASENA_NUEVA]` |
| Zona IANA | Texto con sugerencias | Si | Zona oficial institucional. | Zona instalada en el servidor; no la zona automatica del equipo. | `America/Mexico_City` |
| Motivo | Area de texto | Si | Auditar el alta inicial. | 10 a 2000 caracteres tras recortar. | `Preparar la instalacion autorizada de la institucion de ejemplo.` |
| Confirmo el destino nuevo y el cierre irreversible del asistente | Checkbox final | Si, debe marcarse | Autorizar instalar y sellar. | No basta completar datos; confirma explicitamente destino nuevo y cierre. | Marcar despues de revisar |

Revision, Origen HTTPS y Estado son resultados de solo lectura, no valores elegidos; el
primer usuario queda Administrador activo, sin departamento.
**Ejemplo guiado:** complete los seis campos del administrador, pulse Revisar instalacion,
revise destino/revision/origen, marque la confirmacion y pulse Preparar e instalar o
Instalar y sellar. Espere estado sellado y acceso a `/login`. No cierre para repetir el alta.
**Errores comunes:** confirmacion distinta, zona no instalada o secretos no independientes:
422; prueba invalidada/estado concurrente: 409; fallo parcial: requiere recuperacion, no
reintento destructivo. Fuente de toda la seccion: [asistente](src/app/auth/setup.page.ts),
[validaciones](src/app/auth/setup.validation.ts), [esquemas](backend/app/schemas/installation.py),
[rutas](backend/app/routers/setup.py) y [servicio](backend/app/services/installation.py).

### 2. Inicio de sesion: /login

#### Acceso local

**Para que sirve:** iniciar una sesion con la cuenta OCOTE. **Acceso y requisitos:**
instalacion sellada, cuenta activa y HTTPS. Sin politica, solo Administrador puede entrar
para configurar; el resto de usuarios queda bloqueado. No requiere feature flag.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Correo electronico | Email | Si | Identificar cuenta. | Interfaz required/email/maximo 254; servidor patron usuario@dominio.con-punto, recorta y pasa a minusculas. | `ana@ejemplo.local` |
| Contrasena | Contrasena | Si | Autenticar identidad. | 1 a 128; igualdad exacta, espacios conservados. No obliga a cambiar la contrasena al escribir el correo. | `[TU_CONTRASENA_ACTUAL]` |

**Ejemplo guiado:** escriba correo y secreto por el campo oculto, pulse Entrar; al iniciar
se abre Tareas. **Errores comunes:** 401 por credencial/cuenta no valida; bloqueo temporal
segun politica por fallos; 503 si un usuario no administrador entra antes de Seguridad.
No pruebe reiteradamente secretos adivinados. El navegador necesita Web Locks y cookies
seguras; no se rebaja la seguridad para navegadores incompatibles.

#### Acceso empresarial y retorno OIDC/SAML

**Para que sirve:** usar un proveedor aprobado sin compartir la contrasena del directorio
con el administrador de OCOTE. **Acceso y requisitos:** Integraciones + Acceso institucional,
conector activo/probado, cuenta vinculada o mapeo de aprovisionamiento autorizado.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre del proveedor | Boton de opcion | Si, elegir uno para SSO | Seleccionar un proveedor disponible. | Solo proveedores publicados por el servidor; Mas proveedores pagina la lista. | `Acceso institucional de ejemplo` |

No existen inputs manuales de codigo OAuth, asercion SAML, token ni URL de retorno. La
pagina retira `sso_transaction` de la direccion y valida la transaccion del mismo navegador,
con finalidad login/bind/probe. Continuar, Vincular identidad o Registrar prueba dependen
de esa finalidad; no son acciones intercambiables.
**Ejemplo guiado:** seleccione proveedor; autentiquese en el sitio institucional HTTPS;
al regresar revise el nombre y pulse Continuar. Para un vinculo/prueba se exige sesion
local correspondiente. Descartar elimina la transaccion local pendiente de la pantalla.
**Errores comunes:** transaccion vencida/de otro navegador, respuesta alterada o finalidad
incorrecta: 401; no crear administrador automaticamente ni vincular por coincidencia de correo.

#### Formulario LDAP/AD

**Para que sirve:** autenticar contra un directorio configurado. **Acceso y requisitos:**
proveedor LDAP seleccionado y contexto SSO vigente de 5 minutos; conexion cifrada aprobada.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Usuario del directorio | Texto | Si | Buscar identidad por el atributo configurado. | 1 a 254 caracteres en servidor; interfaz required/maximo 254. | `ana.ejemplo` |
| Contrasena del directorio | Contrasena | Si | Autenticar en LDAP/AD. | 1 a 16384; no es necesariamente la contrasena local OCOTE. Se limpia al terminar/cancelar. | `[CONTRASENA_PERSONAL_DEL_DIRECTORIO]` |

**Ejemplo guiado:** elija LDAP, capture usuario y secreto, pulse Entrar al directorio;
la verificacion/consumo final habilitan la sesion. **Errores comunes:** identidad no
verificada, contexto vencido o red/TLS fallidos: no se permite acceso por fallback local
automatico. Fuente: [paginas de cuenta](src/app/auth/auth.pages.ts),
[auth](backend/app/routers/auth.py), [esquemas SSO](backend/app/schemas/integrations.py),
[identidad](backend/app/services/identity.py), [federacion](backend/app/services/federation.py).

### 3. Mi perfil: /perfil

#### Cambiar contrasena

**Para que sirve:** renovar el secreto personal; cierra las sesiones de la cuenta.
**Acceso y requisitos:** cualquier rol autenticado; politica vigente; sin feature flag.
Nombre, correo y rol se muestran como datos de cuenta, no inputs editables en esta pagina.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Contrasena actual | Contrasena | Si | Reautenticar antes del cambio. | 1 a 128; exacta; sometida al bloqueo persistente por intentos. | `[TU_CONTRASENA_ACTUAL]` |
| Nueva contrasena | Contrasena | Si | Reemplazar el secreto. | Interfaz 12 a 128; servidor minimo institucional 12 a 64 configurado y maximo fijo 128; clases exigidas y lista offline de comprometidas. | `[TU_CONTRASENA_NUEVA_QUE_CUMPLE_LA_POLITICA]` |
| Confirmar nueva contrasena | Contrasena | Si | Confirmar escritura. | Coincide exactamente; interfaz required, sin limite propio; no se envia a API. | Repetir la nueva contrasena |

**Ejemplo guiado:** capture los tres campos, pulse Cambiar contrasena y vuelva a entrar
con el secreto nuevo. **Errores comunes:** 422 por politica/comprometida; 401 por actual
incorrecta; discrepancia de confirmacion bloquea antes de enviar; campos se limpian al
terminar. No use un ejemplo publico como contrasena de produccion.

#### Identidades empresariales: vincular

**Para que sirve:** asociar una identidad externa a su propia cuenta, no crear otro rol.
**Acceso y requisitos:** sesion local y flags Integraciones + Acceso institucional;
proveedor disponible. La vinculacion requiere probar la identidad y consumir la transaccion.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Proveedor | Boton de seleccion | Si | Elegir identidad externa. | Lista autorizada; no introducir URL propia. | `Directorio de ejemplo` |
| Contrasena local actual | Contrasena, modal Vincular | Si | Probar que controla la cuenta OCOTE. | 1 a 128, verificada contra la cuenta local actual. | `[TU_CONTRASENA_ACTUAL]` |
| Usuario del directorio | Texto, segundo modal solo LDAP | Si para LDAP | Autenticar la identidad que vinculara. | 1 a 254. | `ana.ejemplo` |
| Contrasena del directorio | Contrasena, solo LDAP | Si para LDAP | Verificar identidad LDAP. | 1 a 16384. | `[CONTRASENA_PERSONAL_DEL_DIRECTORIO]` |

**Ejemplo guiado:** elija proveedor, confirme secreto local; OIDC/SAML continua en su
proveedor y retorno Vincular identidad; LDAP abre el segundo modal y consume el vinculo.
**Errores comunes:** conflicto de vinculo/identidad o contexto no vigente; no copiar una
identidad de otro usuario ni asumir vinculacion automatica por email.

#### Identidades empresariales: revocar y consultar

**Para que sirve:** retirar su vinculo externo, conservando registro. **Acceso y requisitos:**
su propia cuenta, flags anteriores; una identidad ya revocada no admite repetir la accion.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Contrasena local actual | Contrasena | Si | Reautenticar revocacion. | 1 a 128. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto | Si | Auditar retirada. | 10 a 1000. | `Retirar el vinculo institucional que ya no se utilizara.` |
| Filas por pagina | Selector de consulta | Si, valor existente | Paginar identidades propias. | Subconjunto institucional de 5/10/20/50, siempre conserva 5; no cambia identidades. | `5` |

**Ejemplo guiado:** localice la identidad por emisor/sujeto y estado, pulse Revocar identidad,
complete el modal, guarde y recargue. **Errores comunes:** 409 por version; 401 por actual;
404 si no pertenece a la cuenta. Fuente: [perfil y modales](src/app/auth/auth.pages.ts),
[esquemas](backend/app/schemas/identity.py), [SSO](backend/app/schemas/integrations.py),
[rutas](backend/app/routers/auth.py), [servicios](backend/app/services/federation.py).

### 4. Mi actividad: /mi-actividad

#### Bandeja

**Para que sirve:** consultar avisos propios de recursos autorizados; no todas las tareas
generan aviso sin reglas/ejecucion. **Acceso y requisitos:** cualquier rol autenticado,
Notificaciones activa; no hay bandeja global por escribir esta ruta.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Todas / Solo no leidas | Boton de filtro binario | No | Filtrar la bandeja. | Consulta `unread`, lotes fijos de 5; Mas notificaciones usa cursor, no un numero de pagina escrito. | Solo no leidas |
| Motivo | Area de texto en Marcar notificacion como leida | Si al marcar | Registrar la lectura. | 10 a 1000; version enviada automaticamente. | `Registrar que revise el aviso y su recurso relacionado.` |

**Ejemplo guiado:** filtre no leidas, Abra recurso para consultar el contexto, marque la
notificacion como leida y justifique. **Errores comunes:** 404 por aviso fuera de alcance;
409 por version; el enlace no concede permisos sobre el recurso.

#### Preferencias personales

**Para que sirve:** acordar recepcion, canales y horario silencioso personal. **Acceso y
requisitos:** Notificaciones, sesion propia; elegir Correo no instala SMTP ni garantiza envio.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Acepto recibir notificaciones | Checkbox | Se guarda Si/No | Consentimiento personal. | Booleano; no reemplaza reglas o autorizacion de audiencia. | Marcar |
| Canales aceptados | Selector multiple | Si | Elegir transporte permitido. | 1 a 3, unicos: Bandeja `in_app`, Correo `email`, Mensajeria corporativa `messaging`. | Bandeja |
| Zona horaria IANA | Texto | Si | Interpretar silencio personal. | 1 a 64, IANA instalada; no cambia zona oficial del trabajo. | `America/Mexico_City` |
| Inicio silencioso | Hora | No, junto con fin | Inicio del intervalo. | `HH:MM` de 00:00 a 23:59; ambas horas o ninguna. | `22:00` |
| Fin silencioso | Hora | No, junto con inicio | Fin del intervalo. | `HH:MM`, distinta de inicio; puede cruzar medianoche. | `07:00` |
| Motivo | Area de texto | Si | Auditar preferencias. | 10 a 1000. | `Aceptar avisos de bandeja y evitar interrupciones durante la noche.` |

**Ejemplo guiado:** Editar preferencias, acepte Bandeja, seleccione zona, capture las dos
horas y guarde. **Errores comunes:** 422 por zona/no par de horas/duplicados; 409 si la
version cambio; un canal externo depende ademas de flags, regla y conector.

#### Calendarios privados iCalendar

**Para que sirve:** suscribir un cliente de calendario a fechas propias autorizadas, sin
sincronizar/modificar automaticamente compromisos. **Acceso y requisitos:** Calendario
laboral + Calendarios personales; cuenta activa; custodiar la capacidad privada.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre | Texto, Crear calendario privado | Si | Reconocer suscripcion. | 1 a 120. | `Mis compromisos de trabajo` |
| Expiracion (UTC) | Fecha y hora sin zona visible | Si | Limitar vigencia. | Se envia UTC; al menos 1 minuto futuro y como maximo 90 dias desde crear; hasta 20 feeds vivos por usuario. | Un dia UTC dentro de los proximos 30 dias |
| Motivo | Area de texto al crear | Si | Auditar emision. | 10 a 1000. | `Crear una suscripcion personal para consultar mis compromisos.` |
| Capacidad privada | Area de texto de solo lectura, modal posterior | Generada | Enlace privado completo. | Solo se muestra al emitir; Copiar enlace privado usa portapapeles; no compartir, publicar o incluir en este manual. | Enlace generado por OCOTE, no escrito por el usuario |
| Motivo | Area de texto en Revocar calendario privado | Si al revocar | Invalidar el enlace. | 10 a 1000, version automatica; revocacion conserva registro. | `Retirar la suscripcion que ya no utilizo en mi calendario.` |

**Ejemplo guiado:** pulse Calendario, nombre y vencimiento UTC validos, guarde; copie la
capacidad al cliente aprobado; cierre el modal. Si se divulga, revoque y emita otra, no
espere al vencimiento. **Errores comunes:** 422 por fecha fuera de rango; 413 por limites
de feeds/recursos/archivo; 404 por capacidad no valida. Un enlace es una credencial, no un
URL publico. Fuentes: [Mi actividad](src/app/operations/notifications.page.ts),
[esquemas](backend/app/schemas/notifications.py), [rutas](backend/app/routers/notifications.py),
[servicio](backend/app/services/notifications.py).

## Bloque 1: Catalogos, flujo y organizacion

Solo Administrador accede a estas rutas; Gerente no administra catalogos ni usuarios.
Requieren sesion y politica de Seguridad para las consultas paginadas; no feature flag.
En listas: Recargar consulta de nuevo; Consultar detalle abre datos sin guardar;
Filas por pagina ofrece los tamanos institucionales 5/10/20/50, y las flechas navegan
por cursor. Version y referencias son datos de soporte, no campos que el usuario escribe.
Fuente comun: [pagina administrativa](src/app/admin/admin.page.ts),
[schemas](backend/app/schemas/identity.py), [rutas](backend/app/routers/administration.py),
[reglas](backend/app/services/administration.py), [paginacion](src/app/shared/pager.ts).

### 5. Parametros: /administracion/parametros

**Para que sirve:** definir cuatro datos generales y limites de la operacion. Se relacionan
con identidad visual, puntualidad, carga de archivos y exportaciones. **Acceso y requisitos:**
Administrador; la zona puede existir desde el asistente. No cree de nuevo una clave existente.

#### Crear o editar parametro

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Parametro a crear | Selector fuera del modal | Si para Crear | Elegir una clave faltante. | Solo cuatro claves admitidas y todavia no registradas; en Editar la clave es fija. | `organization_name` |
| organization_name | Texto en modal de esa clave | Si | Nombre institucional. | 1 a 160 tras recortar, valor de texto; editar no modifica claves de otros parametros. | `Institucion de Ejemplo` |
| organization_timezone | Texto en su modal | Si | Zona oficial para fechas/puntualidad. | 1 a 100, IANA valida/instalada; bloqueada desde la primera tarea o evaluacion. | `America/Mexico_City` |
| evidence_max_bytes | Numero entero en su modal | Si | Techo global de evidencia. | 1 a 10485760 bytes, sin decimales; el proveedor puede imponer otro techo menor. | `5242880`, cinco MiB |
| export_max_rows | Numero entero en su modal | Si | Maximo de filas exportables. | 1 a 10000, entero; excederlo rechaza, no trunca. | `1000` |
| Motivo | Area de texto | Si | Auditar alta o modificacion. | 10 a 2000. | `Registrar los limites acordados para el entorno de ejemplo.` |

En cada modal aparece **un solo valor** correspondiente a la clave elegida, no cuatro
inputs simultaneos. **Ejemplo guiado:** seleccione una clave faltante, Crear, capture valor
y motivo, Guardar; repita para las faltantes. Para corregir, use Editar registro de su fila.
**Errores comunes:** 422 tipo/rango/zona invalida; conflicto de clave duplicada; 409
TIMEZONE_LOCKED aunque la nueva zona sea valida. No cambie zona por viajes o para alterar
la puntualidad historica. No requiere Probar ni Activar adicional.

### 6. Prioridades: /administracion/prioridades

**Para que sirve:** catalogar urgencia y orden de seleccion, no porcentaje ni ranking.
**Acceso y requisitos:** Administrador, politica; `normal` debe existir y permanecer activa.

#### Crear o editar prioridad

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Codigo | Texto, solo Crear | Si | Identificador estable. | 1 a 40, empieza letra minuscula; resto minusculas/digitos/guion bajo; unico, inmutable. | `alta` |
| Nombre | Texto | Si | Etiqueta legible. | 1 a 120; puede cambiar sin cambiar el codigo. | `Alta` |
| Posicion | Numero entero | Si | Orden del catalogo. | 0 a 2147483647; no decimal. | `20` |
| Activo | Checkbox | Se guarda Si/No | Disponibilidad para nuevas selecciones. | Booleano; `normal` nunca puede quedar inactiva. | Marcar |
| Motivo | Area de texto | Si | Auditar cambio. | 10 a 2000. | `Agregar una prioridad alta para compromisos urgentes.` |

**Ejemplo guiado:** cree `normal` si falta (nombre Normal, posicion 10, activa); cree Alta
con el ejemplo anterior; guarde y consulte el catalogo. **Errores comunes:** codigo repetido,
mayusculas/espacios en codigo, numero decimal, o desactivar `normal`; 409 por version.
El nombre Normal no sustituye al codigo obligatorio `normal`.

#### Ordenar prioridades y activar/desactivar

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre de cada prioridad, por ejemplo Normal | Un input numerico por fila en Ordenar | Si por cada fila | Cambiar posiciones en una operacion. | Enteros 0 a 2147483647, todos distintos en el lote; 1 a 1000 entradas, IDs/versiones automaticos. | Normal `10`, Alta `20`, Baja `30`, cada una en su input |
| Motivo | Area de texto en Ordenar | Si | Auditar reordenamiento. | 10 a 2000. | `Ordenar las prioridades para facilitar su seleccion.` |
| Motivo | Area de texto en Activar/Desactivar | Si al cambiar estado | Confirmar disponibilidad del registro elegido. | 10 a 2000; no hay checkbox en este modal, el boton fija la accion. No aparece para normal. | `Retirar esta prioridad de las nuevas selecciones.` |

**Ejemplo guiado:** pulse Ordenar, escriba un numero distinto para cada nombre, Guardar.
Para retirar otra prioridad, Desactivar y motivo; para restaurarla, Activar y motivo.
**Errores comunes:** posiciones duplicadas o versiones cambiadas en cualquiera de las filas
rechazan el lote; no reenvie un formulario en conflicto sin descartar/recargar.

### 7. Horizontes: /administracion/horizontes

**Para que sirve:** clasificar duracion flexible del plan/objetivo; no obliga a un plan unico
por anio. **Acceso y requisitos:** Administrador; deben existir exactamente los cinco codigos
oficiales, con `custom` activo. Nombre y fechas son conceptos separados.

#### Crear o editar horizonte

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Codigo | Selector, solo Crear | Si | Clasificacion estable. | Solo `annual`, `semiannual`, `quarterly`, `monthly`, `custom`; unico e inmutable. | `quarterly` |
| Nombre | Texto | Si | Etiqueta del horizonte. | 1 a 120. | `Trimestral` |
| Posicion | Numero entero | Si | Orden de opciones. | 0 a 2147483647. | `30` |
| Activo | Checkbox | Se guarda Si/No | Disponible para nuevos registros. | `custom` protegido activo. Otros pueden inactivarse sin borrar referencias historicas. | Marcar |
| Motivo | Area de texto | Si | Auditar catalogo. | 10 a 2000. | `Registrar el horizonte trimestral acordado para los planes.` |

**Ejemplo guiado:** registre solo faltantes: Anual/annual, Semestral/semiannual,
Trimestral/quarterly, Mensual/monthly y Personalizado/custom; posiciones 10/20/30/40/50,
activos. **Errores comunes:** un sexto codigo o duplicado; `custom` inactivo; ausencia de
alguno bloquea configuracion operativa aunque no lo utilice todavia.

#### Ordenar y disponibilidad de horizontes

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre de cada horizonte | Numero, uno por fila | Si por fila | Ordenar el lote. | 0 a 2147483647, posiciones distintas, 1 a 1000 entradas. | Anual `10`, Semestral `20`, Trimestral `30`, Mensual `40`, Personalizado `50` |
| Motivo | Area de texto en Ordenar | Si | Registrar orden. | 10 a 2000. | `Ordenar los horizontes desde el anual al personalizado.` |
| Motivo | Area de texto en Activar/Desactivar | Si al actuar | Cambiar disponibilidad. | 10 a 2000; boton fija accion; no aparece para custom. | `Desactivar el horizonte mensual para nuevas selecciones.` |

**Ejemplo guiado:** Ordenar, complete todos los numeros, guarde y recargue. Use la accion
de estado solo para horizontes no protegidos que la institucion decida retirar.
**Errores comunes:** numeros iguales en el lote, version cambiada, intentar retirar custom.
No hay Probar/Activar de proveedor; disponibilidad es la propia accion del catalogo.

### 8. Etapas: /administracion/etapas

**Para que sirve:** definir el estado de trabajo y exigencias del movimiento. No cambia
por si misma avance, compromiso ni fechas de tarea. **Acceso y requisitos:** Administrador;
grafo con una inicial activa Abierta y una terminal activa Completada; no feature flag.

#### Crear o editar etapa

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Codigo | Texto, solo Crear | Si | Identidad de etapa. | 1 a 40, patron minusculas/digitos/guion bajo con primera letra; unico/inmutable. | `en_curso` |
| Nombre | Texto | Si | Mostrar estado. | 1 a 120. | `En curso` |
| Posicion | Numero entero | Si | Orden de etapa. | 0 a 2147483647. | `20` |
| Activo | Checkbox | Se guarda Si/No | Disponibilidad. | Inicial y cualquier clase completed deben permanecer activas; ocupada por tareas no puede inactivarse. | Marcar |
| Clase | Selector, solo Crear | Si | Semantica de estado. | `open`, `blocked`, `completed`; inmutable al editar. El modal individual muestra estos codigos. | `open` |
| Etapa inicial | Checkbox, solo Crear | Se guarda Si/No | Etapa de inicio. | Inicial debe ser open, activa, sin exigir motivo/evidencia; semantica inmutable. | No para En curso |
| Requiere motivo | Checkbox | Se guarda Si/No | Exigir justificacion para entrar. | No puede marcarse en inicial; no crea un texto de motivo automaticamente. | Marcar en una etapa Bloqueada |
| Requiere evidencia | Checkbox | Se guarda Si/No | Exigir archivos autorizados al entrar. | No en inicial; archivos deben existir y pertenecer a la misma tarea/subtareas autorizadas. | No en En curso |
| Motivo | Area de texto | Si | Justificar cambio del catalogo. | 10 a 2000, distinto de Requiere motivo de movimientos futuros. | `Agregar una etapa abierta de ejecucion antes del cierre.` |

**Ejemplo guiado:** en un entorno nuevo autorizado, cree Inicio (`inicio`, open, inicial,
activo, sin exigencias, posicion 10), En curso (`en_curso`, open, activo, posicion 20) y
Terminada (`terminada`, completed, activa, posicion 30); despues conecte transiciones.
No se precargan automaticamente. **Errores comunes:** inicial bloqueada/con evidencia,
segunda terminal activa, inactivar una etapa ocupada o dejar caminos incompletos cuando
ya hay trabajo. Durante el catalogo inicial sin tareas/evaluaciones se tolera construccion
incompleta, pero eso no autoriza crear trabajo antes de completar el flujo.

#### Activar/desactivar etapa

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Motivo | Area de texto del modal de estado | Si | Confirmar retirar/reponer etapa no protegida. | 10 a 2000; conserva nombre/posicion/exigencias; no cambia clase o inicial. Boton de estado no se ofrece para inicial/completed. | `Retirar esta etapa sin tareas asignadas del flujo vigente.` |

**Ejemplo guiado:** retire sus conexiones activas de forma que el grafo siga valido y luego
la etapa no ocupada; justifique cada accion. **Errores comunes:** transiciones activas a una
etapa inactiva, tareas ocupando etapa o caminos perdidos: rechazo. No se mueve trabajo ni
se borra historia al guardar un catalogo.

### 9. Transiciones: /administracion/transiciones

**Para que sirve:** autorizar movimientos entre etapas para roles concretos. **Acceso y
requisitos:** Administrador; etapas ya creadas; Gerente nunca figura como rol de movimiento.

#### Crear o editar transicion

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Etapa origen | Selector, solo Crear | Si | Punto de partida. | Etapa existente no completed; distinta de destino; origen no cambia al editar. | Inicio |
| Etapa destino | Selector, solo Crear | Si | Punto de llegada. | Etapa existente; par origen/destino unico; destino no cambia al editar. | En curso |
| Roles permitidos | Selector multiple | Si | Roles que pueden mover. | Unicos entre admin/lider/colaborador; al menos uno; si activa, debe incluir admin. Gerente excluido. | admin y lider |
| Activo | Checkbox | Se guarda Si/No | Habilitar el movimiento. | Activa requiere ambas etapas activas; ninguna salida desde completed; sin autolinks. | Marcar |
| Motivo | Area de texto | Si | Auditar regla. | 10 a 2000. | `Permitir iniciar la ejecucion a administradores y lideres.` |

**Ejemplo guiado:** cree Inicio -> En curso y En curso -> Terminada con admin incluido;
agregue colaborador solo donde la politica institucional lo permita. Revise que **cada**
etapa activa tenga camino a Terminada. **Errores comunes:** origen igual a destino, par
duplicado, salida de terminal, admin ausente o arista activa con extremo inactivo.
Seleccionar un rol no amplifica su alcance de departamento/tarea.

#### Activar/desactivar transicion

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Motivo | Area de texto | Si | Confirmar retirar/reponer movimiento. | 10 a 2000; mantiene extremos y roles; debe conservar un grafo valido. | `Retirar un movimiento redundante sin romper el camino al cierre.` |

**Ejemplo guiado:** compruebe un camino alterno antes de Desactivar; complete motivo y
guarde. **Errores comunes:** 409 por version o grafo que deja una etapa sin llegar a terminal.
No se exige prueba de proveedor, pero el servidor valida el grafo en la misma operacion.

#### Editor integral Grafo de trabajo: formulario existente, entrada no accesible

**Para que sirve:** aplicar etapas y transiciones en conjunto. **Acceso y requisitos:**
Administrador. **Limitacion del checkout:** AdminPage solo ofrece Editar grafo cuando su
seccion es configuracion, pero la ruta exacta `/administracion/configuracion` carga
EnterprisePage y sus cinco pestanas. Por tanto no se promete un acceso desde ese menu.
No use una URL inventada ni comandos administrativos para abrirlo. Se detalla el formulario
implementado para distinguirlo de los modales individuales actualmente accesibles.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Codigo, por etapa | Texto repetido | Si | Identificar etapa. | 1 a 40, patron de codigo; bloqueado en existentes; codigos unicos. | `inicio` |
| Nombre, por etapa | Texto repetido | Si | Etiqueta. | 1 a 120. | `Inicio` |
| Clase, por etapa | Selector repetido | Si | Semantica. | Abierta/open, Bloqueada/blocked, Completada/completed; bloqueada al existir. | Abierta |
| Posicion, por etapa | Numero repetido | Si | Orden. | 0 a 2147483647; editor exige posiciones unicas. | `10` |
| Activa, por etapa | Checkbox repetido | Si/No | Disponibilidad. | Inicial y completed activas. | Marcar |
| Inicial, por etapa | Checkbox repetido | Si/No | Inicio del grafo. | Una activa; open/sin exigencias; bloqueada en existentes. | Marcar en Inicio |
| Requiere motivo, por etapa | Checkbox repetido | Si/No | Condicion del movimiento. | No para inicial. | No en Inicio |
| Requiere evidencia, por etapa | Checkbox repetido | Si/No | Condicion de archivos. | No para inicial. | No en Inicio |
| Origen, por transicion | Selector repetido | Si | Elegir codigo de origen. | Codigo del mismo lote; bloqueado en existentes, no terminal. | `inicio` |
| Destino, por transicion | Selector repetido | Si | Elegir codigo destino. | Diferente, par unico; bloqueado en existentes. | `terminada` |
| Roles, por transicion | Selector multiple repetido | Si | Autorizar movimiento. | admin/lider/colaborador unicos, admin obligatorio si activa. | admin |
| Activa, por transicion | Checkbox repetido | Si/No | Habilitar arista. | Ambos extremos activos. | Marcar |
| Motivo del cambio | Area de texto unica | Si | Justificar todo el grafo. | 10 a 2000, se asigna a los cambios. | `Configurar el flujo completo autorizado para el entorno de ejemplo.` |

**Ejemplo guiado de estructura, no de acceso disponible:** dos etapas Inicio/open/inicial
y Terminada/completed, posiciones 10/20 activas, una transicion con admin. El editor admite
2 a 100 etapas y 1 a 1000 transiciones. Etapa/Transicion agregan filas; Quitar fila solo
aparece para filas nuevas; Cancelar no aplica. Si se habilita una entrada autorizada,
Guardar grafo valida/aplica todo. **Errores comunes:** omitir registros existentes, alterar
semanticas bloqueadas, pares/posiciones repetidos o sin caminos; no eliminar existentes
del lote para simular borrado. Fuente: [editor](src/app/admin/workflow.editor.ts),
[rutas reales](src/app/app.routes.ts), [servicio](backend/app/services/administration.py).

### 10. Departamentos: /administracion/departamentos

**Para que sirve:** organizar alcances de usuarios y objetivos; no es una etiqueta libre.
**Acceso y requisitos:** Administrador; politica; antecede a Lider/Colaborador y objetivos.

#### Crear o editar departamento

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Codigo | Texto, solo Crear | Si | Identidad estable. | 1 a 40, primera letra minuscula y resto minusculas/digitos/guion bajo; unico/inmutable. | `operaciones` |
| Nombre | Texto | Si | Denominacion visible. | 1 a 120. | `Operaciones de Ejemplo` |
| Activo | Checkbox | Si/No | Disponibilidad. | Booleano; inactivar falla con usuarios activos u objetivos de planes no cerrados. | Marcar |
| Motivo | Area de texto | Si | Auditar alta/edicion. | 10 a 2000. | `Crear el departamento para organizar el trabajo de ejemplo.` |

**Ejemplo guiado:** Crear, codigo/nombre/activo/motivo, Guardar; luego cree usuarios del
departamento. **Errores comunes:** codigo duplicado; 409 DEPARTMENT_HAS_ACTIVE_USERS o
DEPENDENCY_CONFLICT al inactivar. No retire departamento para ocultar trabajo pendiente.

#### Activar/desactivar departamento

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Motivo | Area de texto | Si | Confirmar estado. | 10 a 2000; boton fija activar/desactivar; mismas restricciones de dependencias. | `Retirar un departamento que ya no tiene operaciones abiertas.` |

**Ejemplo guiado:** revise usuarios y planes antes de Desactivar, justifique y guarde;
Activar lo repone si cumple reglas. **Errores comunes:** dependencias pendientes o version
distinta; no cambia automaticamente departamentos de usuarios/objetivos.

### 11. Usuarios: /administracion/usuarios

**Para que sirve:** altas humanas, roles/alcances, disponibilidad y restablecimiento de
contrasena. **Acceso y requisitos:** Administrador; Seguridad y departamentos activos para
Lider/Colaborador. No se crea una cuenta desde un actor de servicio o una API key.

#### Crear o editar usuario

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Correo | Email, solo Crear | Si | Identidad de acceso. | Maximo 254, patron correo, minusculas canonicas, unico/inmutable al editar. | `luz@ejemplo.local` |
| Contrasena inicial | Contrasena, solo Crear | Si | Secreto de acceso. | Interfaz 12 a 128; servidor minimo institucional, clases y lista offline de comprometidas; no se muestra despues. | `[CONTRASENA_INICIAL_PRIVADA_DE_LUZ]` |
| Nombre | Texto | Si | Identidad legible. | 1 a 120. | `Luz Ejemplo` |
| Rol | Selector | Si | Capacidad funcional. | Valores exactos admin, gerente, lider, colaborador; el selector generico muestra estos codigos. | lider |
| Departamento | Selector | Si para lider/colaborador | Limitar trabajo. | Existente/activo; opcional para admin/gerente, no prohibido. Un departamento conservado inactivo se puede mostrar pero el servidor rechaza seleccion invalida. | Operaciones de Ejemplo |
| Activo | Checkbox | Si/No | Permitir acceso. | No retirar ultimo administrador activo; cambios de rol/departamento/activo rechazados si tiene tareas abiertas. | Marcar |
| Motivo | Area de texto | Si | Justificar alta/cambio. | 10 a 2000. | `Crear el liderazgo autorizado del departamento de operaciones.` |

**Ejemplo guiado:** cree Lider del departamento activo; despues un Colaborador en el mismo
departamento; entregue secreto por canal privado. Guardar no habilita modulos ni concede
alcance por nombre. **Errores comunes:** 422 PASSWORD_POLICY_NOT_MET/departamento invalido;
409 LAST_ACTIVE_ADMIN o USER_HAS_OPEN_TASKS; un cambio de seguridad valido revoca sesiones.
Editar nombre no permite cambiar correo ni reescribir asignaciones previas.

#### Activar/desactivar usuario

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Motivo | Area de texto | Si | Confirmar acceso/no acceso. | 10 a 2000, boton fija estado; conserva rol/departamento/nombre. Mismos limites ultimo admin/tareas abiertas. | `Desactivar la cuenta sin trabajo pendiente por fin de colaboracion.` |

**Ejemplo guiado:** reasigne primero por flujos autorizados cualquier trabajo abierto,
despues Desactivar y motivo. **Errores comunes:** cuenta conserva tareas abiertas o es
ultimo admin; no fuerce el cierre de tareas para eliminar el control.

#### Restablecer contrasena

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nueva contrasena | Contrasena | Si | Restablecer secreto de la cuenta elegida. | 12 a 128 en interfaz, politica real en servidor; no hay confirmacion adicional en este modal. | `[NUEVA_CONTRASENA_PRIVADA_DE_LUZ]` |
| Motivo | Area de texto | Si | Auditar restablecimiento. | 10 a 2000; version automatica. | `Restablecer el acceso solicitado por la titular verificada.` |

**Ejemplo guiado:** verifique persona/correo, Restablecer contrasena, secreto privado y
motivo; guarde, entregue por canal autorizado; sesiones de esa cuenta quedan revocadas.
**Errores comunes:** politica no cumplida o version distinta. No exige el secreto anterior
del usuario ni conocerlo; tampoco convierte al usuario en Administrador.

### 12. Auditoria: /administracion/auditoria

**Para que sirve:** revisar hechos registrados, actores humanos/tecnicos y cambios antes/despues,
sin modificar historia. **Acceso y requisitos:** Administrador y politica para paginacion;
no feature flag. Gerente no accede a esta consola por sus permisos de analitica.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Filas por pagina | Selector de consulta | Valor ya seleccionado | Tamano del lote. | Solo tamanos institucionales de 5/10/20/50; API maximo 100, pero no se ofrece 100 en UI. | `10` si esta habilitado |

**Consultas reales:** Recargar, Primera pagina, Anterior, Siguiente, Consultar detalle y
Cerrar detalle. No hay formulario de filtros por fecha/evento/actor ni buscador de auditoria
en esta pantalla: no se deben inventar. La lista se pagina por ID, no promete orden
cronologico descendente. Instante, Evento, Actor, Entidad y Resultado son salidas.
Detalle muestra nombres autorizados y antes/despues; Datos para soporte conserva codigo,
referencia y request_id. Un nombre no disponible no autoriza inventar una identidad.
**Ejemplo guiado:** despues de guardar un cambio autorizado, Recargar, navegue y Consulte
detalle del evento correspondiente; compare entidad/accion/motivo y referencias de soporte,
no solo el nombre actual. **Errores comunes:** 403 por rol, 422 por tamano no permitido;
un evento no puede editarse ni eliminarse para corregir una operacion. La lectura enriquecida
no convierte el nombre actual en captura historica inmutable.

#### Historial de releases: /administracion/releases

**Para que sirve:** consultar intentos/revisiones/estado, no ejecutar actualizacion.
**Acceso y requisitos:** Administrador/politica; no flag ni permiso de instalacion por consultar.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Filas por pagina | Selector de consulta | Valor existente | Paginar intentos. | Tamanos institucionales 5/10/20/50; cursor automatico. | `5` |

**Ejemplo guiado:** abra Releases, recargue y consulte detalle de un intento; revise estado
y resultado, no declare migracion solo porque existe una fila. **Errores comunes:** asumir
que Consultar detalle ejecuta release o que un intento fallido puede borrarse; son solo
lecturas, no hay formulario de migrar/restaurar desde esta lista.

## Bloque 2: Configuracion, custodia, colaboracion e integraciones

### 13. Configuracion institucional: /administracion/configuracion

Administrador exclusivamente. Cinco pestanas: Seguridad, Modulos, Branding, Calendarios
y Almacenamiento externo. No son cinco fases que automaticen servicios; cada cambio tiene
su formulario y revision. Fuentes de esta seccion: [pagina](src/app/admin/enterprise.page.ts),
[schemas](backend/app/schemas/enterprise.py), [servicio](backend/app/services/enterprise.py),
[rutas](backend/app/routers/enterprise.py).

#### Seguridad: Politicas de seguridad

**Para que sirve:** definir reglas de contrasena, plazos de sesion, bloqueo por fallos,
paginacion y limites de lotes. **Acceso y requisitos:** Administrador con secreto actual;
puede configurar la primera politica antes de usar listas. Sin flag. Maximo de contrasena
128 y comprobacion offline de comprometidas son fijos, no casillas para deshabilitar.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Longitud minima | Numero entero | Si | Minimo al crear/cambiar contrasena. | 12 a 64; maximo fijo 128 no configurable. | `14` |
| Mayusculas | Checkbox | Si/No | Exigir al menos una mayuscula. | Booleano; se evalua en nuevos secretos, no recorta caracteres. | Marcar |
| Minusculas | Checkbox | Si/No | Exigir al menos una minuscula. | Booleano. | Marcar |
| Digitos | Checkbox | Si/No | Exigir al menos un digito. | Booleano. | Marcar |
| Simbolos | Checkbox | Si/No | Exigir caracter no alfanumerico. | Debe ser tambien no espacio; espacios no satisfacen esta politica. | Marcar |
| Acceso (segundos) | Numero entero | Si | Duracion de credencial de acceso. | 60 a 600. | `300` |
| Sesion absoluta (segundos) | Numero entero | Si | Maximo desde el inicio de la familia de sesion. | 3600 a 604800. | `28800` |
| Inactividad (segundos) | Numero entero | Si | Maximo sin actividad. | 60 a 3600. | `1800` |
| Umbral de intentos | Numero entero | Si | Fallos que activan bloqueo. | 3 a 10. | `5` |
| Ventana de intentos (segundos) | Numero entero | Si | Periodo de conteo de fallos. | 60 a 900. | `300` |
| Bloqueo (segundos) | Numero entero | Si | Duracion del bloqueo. | 60 a 3600. | `900` |
| Tamanos de pagina | Selector multiple | Si | Opciones de listados. | 1 a 4 opciones unicas de 5/10/20/50; conservar 5 es obligatorio. | 5, 10 y 20 |
| Filas de importacion | Numero entero | Si | Tope del lote. | 1 a 1000. | `500` |
| Bytes de importacion | Numero entero | Si | Tamano del archivo. | 1 a 10485760. | `5242880` |
| Bytes de exportacion | Numero entero | Si | Tamano del resultado. | 1 a 16777216. | `8388608` |
| Contrasena actual | Contrasena | Si | Reautenticar administrador. | 1 a 128, exacta; 401 por fallo, 429 mientras bloqueado. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto | Si | Auditar revision de politica. | 10 a 1000. | `Establecer los limites de acceso y archivos acordados por la institucion.` |

**Ejemplo guiado:** Configurar, complete todos los numeros y casillas, conserve 5, secreto
actual y motivo, Guardar. Recargue para confirmar revision. No hay prueba/activacion separada:
la politica se aplica al guardar. Los plazos son controles independientes: acceso breve,
inactividad y limite absoluto; vence al cumplirse cualquiera de sus condiciones. No hay en
el esquema una desigualdad adicional que obligue `acceso < inactividad < absoluta`; no se
debe inventar, aunque escoger limites coherentes sea aconsejable.
**Errores comunes:** 422 por decimales/rango/lista sin 5; 409 por version; 401/429 por actual;
503 si la lista offline de contrasenas no esta disponible. No se consulta la contrasena
en Internet ni se deshabilita el control para continuar.

#### Modulos: Disponibilidad de cada funcion

**Para que sirve:** habilitar capacidades opcionales de la tabla maestra de 29.
**Acceso y requisitos:** Administrador; modulo instalado; revisar sus dependencias primero.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Activo | Checkbox por modulo, dentro de modal | Si/No | Guardar disponibilidad. | Booleano; solo codigo instalado conocido. No configura dependencias automaticamente. | Marcar Subtareas |
| Contrasena actual | Contrasena | Si | Autorizar cambio sensible. | 1 a 128. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto | Si | Auditar habilitacion/retirada. | 10 a 1000. | `Habilitar subtareas para dividir las tareas autorizadas del departamento.` |

**Ejemplo guiado:** Configurar la fila Subtareas, marque Activo, complete secreto/motivo,
guarde y recargue; repita solo para capacidades acordadas. **Errores comunes:** activar un
modulo no instalado/ajeno, version distinta o dependencias apagadas; un flag no otorga rol,
no inicia worker ni homologacion de proveedor. Desactivado no significa registros borrados.

#### Branding: colores y vista previa

**Para que sirve:** preparar identidad legible sin publicarla todavia. **Acceso y requisitos:**
Administrador; sin flag para la identidad. Solo cuatro controles de color editables; no una
paleta completa ni campos CSS libres.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Color principal | Selector de color | Valor existente | Fondo principal. | `primary`, exactamente hexadecimal #RRGGBB; contraste con on-primary >=4.5. | `#B85A1E` |
| Color principal oscuro | Selector de color | Valor existente | Hover y contorno. | `primary-dark`, #RRGGBB; texto encima y color sobre blanco >=4.5. | `#7A3810` |
| Texto sobre el color principal | Selector de color | Valor existente | Color del texto principal. | `on-primary`, #RRGGBB; contraste contra principal y principal oscuro >=4.5. | `#FFFFFF` |
| Foco de teclado | Selector de color | Valor existente | Indicador de foco visible. | `focus`, #RRGGBB; contraste contra blanco y #F6F4F0 >=4.5. | `#2B5B84` |

Se revisan normal, hover, outline, focus_surface, focus_background y error. Error conserva
el par institucional fijo. El contraste se compara sin redondear, aunque el resultado
visible tenga dos decimales. **Ejemplo guiado:** prepare colores, revise las seis razones;
cuando todas sean >=4.5 use Guardar identidad. **Errores comunes:** 422 por token no
permitido/color invalido/contraste; una vista previa aceptable no certifica toda la aplicacion
en WCAG AA. Fuentes: [tokens](src/app/core/configuration.ts), [contraste](backend/app/core/branding.py).

#### Branding: Guardar identidad

**Para que sirve:** publicar textos, colores preparados y logo seleccionado. **Acceso y
requisitos:** Administrador, contraste valido, logo privado valido si se selecciono uno.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre institucional | Texto | Si | Nombre de organizacion compartido con Parametros. | UI/esquema 1 a 160; servicio limita nombre nuevo/cambiado a 120; uno existente >120 puede conservarse sin cambiar. Sin < ni >. | `Institucion de Ejemplo` |
| Bienvenida | Area de texto | No | Texto institucional de bienvenida. | Maximo 500, sin < ni >; vacio se guarda como texto vacio. | `Bienvenido al espacio de trabajo institucional.` |
| Pie institucional | Area de texto | No | Texto de pie. | Maximo 500, sin < ni >. | `Uso interno de la institucion de ejemplo.` |
| Contrasena actual | Contrasena | Si | Reautenticar publicacion. | 1 a 128. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto | Si | Auditar identidad completa. | 10 a 1000. | `Publicar los textos y colores oficiales acordados.` |

**Ejemplo guiado:** Guardar identidad, revise nombre/textos, secreto y motivo; Guardar
publica la paleta y logo pendientes. **Errores comunes:** 422 por nombre cambiado >120,
HTML/color no permitido/logo invalido; 409 si cambio el perfil **o** el parametro de nombre.
No hay editor HTML ni entrada de codigo ejecutable.

#### Branding: logotipo privado y restablecimiento

**Para que sirve:** revisar una imagen antes de usarla o volver a la identidad OCOTE.
**Acceso y requisitos:** Administrador; para subir, validador de archivos activo/configurado.
La imagen privada se recodifica y no se usa como logo hasta Guardar identidad.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Logotipo PNG o JPEG | Selector de archivo fuera del modal | Si para registrar | Elegir imagen oficial. | PNG/JPEG real, 1 byte a 1048576 bytes; una sola imagen/frame, hasta 4096 por lado y 4194304 pixeles; firma/formato real, escaneo y recodificacion; resultado <=1 MiB. No SVG/GIF/WebP como archivo subido. | `logo-institucion-ejemplo.png` de 200 KiB |
| Contrasena actual | Contrasena en Registrar logotipo privado | Si al subir | Autorizar registro. | 1 a 128. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto en Registrar logotipo privado | Si al subir | Auditar imagen. | 10 a 1000. | `Registrar el logotipo oficial aprobado para la identidad institucional.` |
| Contrasena actual | Contrasena en Restablecer OCOTE | Si al restablecer | Autorizar vuelta al respaldo. | 1 a 128; no borra tareas ni parametros ajenos. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto en Restablecer OCOTE | Si al restablecer | Auditar reinicio visual. | 10 a 1000; restaura nombre OCOTE/textos vacios/colores base/logo institucional. | `Restablecer la identidad de respaldo OCOTE por decision institucional.` |

**Ejemplo guiado:** seleccione PNG oficial, complete registro; revise vista previa y
despues Guardar identidad. Para volver a OCOTE, Restablecer OCOTE y confirme el modal.
**Errores comunes:** 413 tamano/pixeles, 415 formato/firma/imagen, 422 archivo rechazado,
503 validador indisponible; no renombre un ejecutable a PNG ni habilite fallback automatico.

#### Calendarios: crear o editar jornada

**Para que sirve:** definir jornadas y herencia de dias no laborables. **Acceso y requisitos:**
Administrador, politica para listar; departamento activo para alcance departamental. La
configuracion administrativa no depende de activar calendario para el resto del producto.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre | Texto | Si | Identificar jornada. | 1 a 120. | `Jornada institucional` |
| Alcance | Selector | Si | General o departamento. | Toda la organizacion/organization o Departamento/department; alcance inmutable al editar. | Toda la organizacion |
| Departamento | Selector | Si para department | Vincular jornada especifica. | Activo existente; nulo para general; departamento inmutable al editar. | Operaciones de Ejemplo si departamental |
| Herencia | Selector | Si | Mantener o sustituir jornada general. | Conservar calendario general/inherit o Sustituir calendario general/replace; organization exige replace. | Sustituir calendario general |
| Dias laborales | Selector multiple | Si | Dias de semana con trabajo. | Al menos uno de Lunes a Domingo; mascara 1 a 127. Con inherit se usan dias generales y se agregan festivos departamentales, no se combinan mascaras de jornadas. | Lunes a Viernes |
| Contrasena actual | Contrasena | Si | Reautenticar configuracion. | 1 a 128. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto | Si | Auditar jornada. | 10 a 1000. | `Definir la jornada laboral de lunes a viernes de la institucion.` |

**Ejemplo guiado:** Calendario, nombre/alcance general/replace/Lunes-Viernes, secreto/motivo,
Guardar; despues Festivos para esa jornada. **Errores comunes:** ningun dia, general con
inherit, departamento faltante/inactivo; 409 CALENDAR_SCOPE_IMMUTABLE al cambiar alcance.
No se recalculan compromisos originales por guardar calendario.

#### Calendarios: consulta anual y festivos

**Para que sirve:** consultar y registrar dias no laborables en un calendario seleccionado.
**Acceso y requisitos:** Administrador y calendario previo; consulta no guarda configuracion.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Anio | Numero de consulta | Si, ya existente | Consultar los festivos del anio. | Entero 1900 a 9998; otro valor no se aplica a la consulta. | `2027` |
| Fecha civil | Fecha, solo Crear festivo | Si | Dia no laboral. | Fecha ISO real; al editar no aparece y se conserva, no puede cambiarse. | `2027-01-01` |
| Nombre | Texto | Si | Describir dia. | 1 a 120. | `Descanso institucional de ejemplo` |
| Activo | Checkbox | Si/No | Considerar/no considerar el festivo. | Booleano; marcar explicitamente en alta si debe excluirse del computo. | Marcar |
| Contrasena actual | Contrasena del modal | Si al guardar | Autorizar cambio. | 1 a 128. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto del modal | Si al guardar | Auditar festivo. | 10 a 1000. | `Registrar el descanso institucional aprobado para el calendario.` |

**Ejemplo guiado:** elija calendario, anio, Festivo, fecha/nombre/activo y confirmacion;
Guardar. Para corregir nombre/estado, Editar festivo; para otro dia, alta distinta.
**Errores comunes:** anio de consulta invalido, fecha imposible, conflicto de fecha/version,
editar festivo de otra jornada o intentar mover su fecha. Cambiar Anio no crea festivos.

#### Calendarios: Calcular fecha

**Para que sirve:** obtener una fecha orientativa sin cambiar planes/tareas. **Acceso y
requisitos:** Administrador, calendario efectivo configurado incluso para computo natural.
No es una aprobacion de cambio de compromiso.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Departamento | Selector | No | Resolver calendario efectivo. | Departamento seleccionado o calendario general si vacio. | Operaciones de Ejemplo |
| Fecha inicial | Fecha | Si | Base del desplazamiento. | ISO real. | `2027-01-04` |
| Dias de desplazamiento | Numero entero | Si | Cuantos dias sumar. | 0 a 365; computo avanza despues de la fecha inicial; 0 devuelve inicial. | `5` |
| Computo | Selector | Si | Naturales o laborales. | Dias naturales/natural o Dias laborales/business; laborales excluyen festivos activos y dias no laborales. | Dias laborales |
| Contrasena actual | Contrasena requerida por el modal compartido | Si en UI | Campo heredado del editor institucional. | 1 a 128; esta consulta no lo envia a calendar-preview ni reautentica en el servidor. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto heredada | Si en UI | Campo heredado del editor. | 10 a 1000; no enviado ni auditado por la consulta calendar-preview. | `Consultar una fecha orientativa sin modificar compromisos.` |

**Ejemplo guiado:** Calcular fecha, elija ejemplo y complete los campos de UI, Guardar;
lea Fecha resultante. **Errores comunes:** 503 calendario faltante, 422 fecha fuera del
calendario representable, 413 limite de recorrido. No suponga que el resultado cambia
automaticamente el compromiso ni que registra una solicitud de fecha.

#### Almacenamiento externo: formulario comun S3/MinIO y Azure Blob

**Para que sirve:** registrar un destino privado de evidencias. **Acceso y requisitos:**
Administrador, Integraciones activa, destino y red/credencial aprobados; department activo
si corresponde. MinIO se configura como S3 compatible; no es un tercer tipo libre.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre del destino | Texto | Si | Nombre administrativo. | 1 a 120. | `Evidencias privadas de ejemplo` |
| Alcance | Selector | Si | General/departamental. | organization o department; cambios con evidencias vinculadas requieren migracion supervisada. | Toda la organizacion |
| Departamento | Selector | Si para department | Asociar destino. | Activo existente; nulo para general. | Operaciones de Ejemplo |
| Endpoint HTTPS | Texto | Si | Servicio de objetos. | 1 a 2048; HTTPS, hostname, sin usuario/password/query/fragmento, ruta vacia o /; puerto 1 a 65535. | `https://objetos.ejemplo.local` |
| Prefijo privado aislado | Texto | Si | Espacio propio dentro del destino. | 1 a 200, inicia alfanumerico, resto alfanumerico/guion/guion bajo/barra; no .., // ni barra final. | `ocote/instancia-ejemplo` |
| Direcciones IP aprobadas | Area de texto | Si | Fijar destinos de red. | UI maximo 1600; separar por espacios, comas o lineas; servidor 1 a 32 IPv4/IPv6, sin link-local/multicast/indeterminadas/reservadas/IPv4 mapeada en IPv6; DNS debe resolver solo aprobadas. | Lista real aprobada por soporte, no IP ilustrativa |
| Endpoint privado aprobado | Checkbox | Si/No | Permitir direccion no global aprobada. | Necesario para IP no global; no elimina rechazos de direcciones peligrosas. | Marcar solo con aprobacion |
| Destino privado confirmado | Checkbox | Si, debe marcarse | Afirmar acceso privado. | Literal true; el servicio comprueba privacidad en pruebas/uso. | Marcar despues de verificar |
| Timeout conexion (s) | Numero entero | Si | Espera de conexion. | 1 a 10. | `5` |
| Timeout lectura (s) | Numero entero | Si | Espera de lectura. | 1 a 30. | `15` |
| Limite de evidencia (bytes) | Numero entero | Si | Techo del destino. | 1 a 10485760; se combina con parametro/otros limites, no los sobreescribe. | `5242880` |
| Tipos MIME | Selector multiple | Si | Formatos aceptados. | 1 a 3 unicos: application/pdf, image/png, image/jpeg. | Los tres si estan autorizados |
| Contrasena actual | Contrasena | Si | Reautenticar configuracion. | 1 a 128. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto | Si | Auditar revision. | 10 a 1000. | `Configurar el destino privado aprobado para las evidencias.` |

No hay campo editable de retencion en este modal: se envia `retention_days:null`; las
politicas de conservacion tienen su propia consola. **Ejemplo guiado:** S3 compatible o
Azure Blob, capture datos comunes y la variante siguiente; Guardar deja inactivo y elimina
prueba vigente. **Errores comunes:** 422 prefijo/URL/red/no privacidad; 409 cambio de tipo,
version o EVIDENCE_STORAGE_MIGRATION_REQUIRED. No mueva rutas/contenedores con evidencias
ya vinculadas como si fuera una simple edicion.

#### Almacenamiento externo: campos S3 compatible/MinIO

**Para que sirve:** completar la configuracion S3 y secretos write-only. **Acceso y requisitos:**
los anteriores; credencial del destino, no token humano de OCOTE. Se combinan con todos los
campos comunes, incluida contrasena actual/motivo.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Bucket | Texto | Si | Contenedor S3. | 3 a 63, minusculas/digitos/punto/guion; inicio/fin alfanumericos; no .., .-, -., ni literal IPv4. | `evidencias-ejemplo` |
| Region | Texto | Si | Region de firma. | 1 a 64, letras/digitos/guion/guion bajo. | Region exacta aprobada por soporte |
| Estilo de direccion | Selector | Si | Direccion con ruta/path o subdominio/virtual_hosted. | Solo ambos estilos tipados; DNS/TLS debe soportar elegido. | Direccion con ruta para MinIO aprobado |
| Nueva access key | Contrasena | Si en alta; opcional al editar | Identificador de credencial. | UI maximo 128; esquema 1 a 256; no se recupera por GET. Para reemplazar credencial, enviar access y secret completos. | `[ACCESS_KEY_DEL_DESTINO]` |
| Nueva secret key | Contrasena | Si en alta; opcional al editar | Secreto de firma. | UI maximo 256; esquema 1 a 1024; espacios preservados. | `[SECRET_KEY_DEL_DESTINO]` |
| Nuevo session token | Contrasena | No | Token de credencial temporal. | 1 a 16384 si presente; vacio se envia null. No sirve por si solo para reemplazar una credencial incompleta. | Dejar vacio si no aplica |

**Ejemplo guiado:** complete campos comunes, bucket/region/estilo y par access-secret;
Guardar; despues Probar y Activacion de destino privado. Al editar sin rotar, deje los
tres secretos vacios; no existen secretos prellenados. **Errores comunes:** credenciales
parciales, bucket invalido, DNS/TLS no soporta el subdominio, destino publico o firma fallida.

#### Almacenamiento externo: campos Azure Blob

**Para que sirve:** completar destino Azure con clave compartida. **Acceso y requisitos:**
campos comunes completos y cuenta/contenedor aprobados. No se afirma identidad administrada
porque este formulario solo soporta shared_key.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Contenedor | Texto | Si | Contenedor privado. | 3 a 63, minusculas/digitos/guion, inicio/fin alfanumericos, no --. | `evidencias-ejemplo` |
| Cuenta Azure | Texto | Si | Cuenta firmante. | 3 a 24, minusculas y digitos. | `ocoteejemplo` |
| Autenticacion | Selector | Si | Metodo soportado. | Solo Clave compartida/shared_key. | Clave compartida |
| Nueva clave de cuenta | Contrasena | Si en alta; opcional al editar | Secreto de firma. | UI maximo 512; esquema 1 a 1024; en uso Base64 valido que decodifique 32 a 128 bytes. | `[CLAVE_AZURE_ENTREGADA_POR_SOPORTE]` |

**Ejemplo guiado:** complete comunes y Azure, Guardar; Probar y Activacion de destino.
Al editar sin rotar deje clave vacia. **Errores comunes:** 422 contenedor/cuenta, firma
invalida o privacidad no verificada; 503 del proveedor. No pegue un certificado o password
humano en la clave de cuenta.

#### Almacenamiento externo: Probar y Activacion

**Para que sirve:** separar revision guardada, prueba real y uso activo. **Acceso y
requisitos:** Administrador, Integraciones; destino guardado y validador preparado al activar.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Contrasena actual | Contrasena en Probar destino privado | Si | Autorizar prueba acotada. | 1 a 128. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto en Probar | Si | Auditar verificacion. | 10 a 1000; prueba mantiene destino inactivo aunque apruebe. | `Verificar el acceso privado y la operacion aislada del destino aprobado.` |
| Activo | Checkbox en Activacion de destino privado | Si/No | Habilitar/deshabilitar uso. | Para true: revision probada igual a revision actual y prueba <=10 minutos; ningun otro storage activo del mismo alcance; validador disponible. | Marcar despues de prueba aprobada |
| Contrasena actual | Contrasena en Activacion | Si | Reautenticar cambio. | 1 a 128. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto en Activacion | Si | Auditar uso del destino. | 10 a 1000. | `Activar la revision privada que acaba de aprobar su prueba.` |

**Ejemplo guiado:** Guardar -> Probar -> confirmar Prueba aprobada/Destino inactivo ->
recargue -> Activacion, marque Activo, confirme. No edite entre prueba y activacion.
**Errores comunes:** 409 FRESH_VERIFICATION_REQUIRED o ANOTHER_STORAGE_PROVIDER_ACTIVE;
503 validador/proveedor; al reprobar vuelve a estar inactivo. Fuentes de destinos:
[servicio](backend/app/services/object_integrations.py), [red/firma](backend/app/core/object_storage.py).

### 14. Salud y custodia: /administracion/infraestructura

Administrador; cuatro pestanas Salud, Proveedores, Boveda y Custodia. No flag para estas
operaciones locales. Fuentes: [pagina](src/app/admin/platform.page.ts),
[schemas](backend/app/schemas/platform.py), [rutas](backend/app/routers/platform.py),
[servicio](backend/app/services/platform.py).

#### Salud

**Para que sirve:** informar boveda, contactos, revision de evidencia y modo de validacion.
**Acceso y requisitos:** Administrador/sesion y acceso a la instancia. No tiene formulario
de guardar ni campo editable: Recargar salud vuelve a consultar.

Las salidas son Boveda, Custodia del cliente, Configuracion de evidencias, Validacion de
archivos y Aceptacion operativa cliente. Activa y verificada indica configuracion/revision,
no certifica disponibilidad perpetua ni homologacion real. Aceptacion operativa se muestra
Pendiente; completar contactos no cambia esa conclusion.
**Ejemplo guiado:** Recargar salud, confirme proveedor/storage y contacte soporte si Cargas
cerradas. **Errores comunes:** 503 por boveda/BD/instancia indisponibles o asumir que una
lectura de salud aprueba restauracion/antivirus real. No hay boton Reparar, reset ni SQL.

#### Proveedores: elegir validador

**Para que sirve:** elegir la configuracion que se muestra junto al storage local.
**Acceso y requisitos:** Administrador; proveedor/motor aprobado disponible en el host.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Proveedor de validacion de archivos | Selector de vista | Valor existente | Mostrar proveedor a configurar. | Windows Defender (recomendado en Windows), ClamAV o Solo validacion estructural (sin antivirus); elegir no guarda, prueba ni activa. | Windows Defender |

**Ejemplo guiado:** elija motor aprobado, Configure, Guardar, Probar, Activacion. **Errores
comunes:** pensar que seleccionar cambia proveedor activo o que un fallo habilita Solo
formato. Sin un validador unico activo con revision probada, se bloquean archivos.

#### Proveedores: Almacenamiento privado local

**Para que sirve:** preparar un espacio privado de evidencias por instancia. **Acceso y
requisitos:** Administrador, ruta absoluta autorizada fuera de checkout, sin enlaces; no
modifica permisos de una carpeta ajena para hacerla admisible.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Directorio privado absoluto | Texto | Si | Carpeta raiz de evidencia. | 1 a 500; absoluta, sin .., symlinks/junctions ni ancestros .git, fuera del checkout; ACL privada verificada. Prepara raiz/quarantine/objects nuevos de forma idempotente. Cambiarla con evidencias existentes exige migracion. | Conservar la ruta absoluta prellenada por OCOTE, no escribir variables sin expandir |
| Motivo | Area de texto | Si | Auditar preparacion. | 10 a 1000; este modal no pide contrasena actual. | `Preparar el espacio privado de evidencias de esta instancia.` |

**Ejemplo guiado:** Configurar almacenamiento, revise ruta sugerida, motivo, Guardar;
Probar y despues Activacion. **Errores comunes:** 503 carpeta no privada/enlace/repositorio;
409 EVIDENCE_STORAGE_MIGRATION_REQUIRED; no copiar una ruta personal de otro equipo.
Fuente de ruta/ACL: [almacenamiento local](backend/app/core/evidence.py).

#### Proveedores: Windows Defender

**Para que sirve:** revisar con Defender nativo disponible en ubicacion del sistema
verificada. **Acceso y requisitos:** Administrador, Windows y MpCmdRun disponible; no permite
escribir ejecutables/rutas/comandos arbitrarios ni instala Defender.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Timeout Defender (segundos) | Numero entero | Si | Presupuesto de la revision. | 1 a 120; fallo/timeout bloquea, no cambia de motor. | `30` |
| Motivo | Area de texto | Si | Auditar configuracion. | 10 a 1000. | `Configurar el tiempo de espera de Defender aprobado en Windows.` |

**Ejemplo guiado:** seleccione Defender, Configurar, 30 y motivo, Guardar -> Probar ->
Activacion. **Errores comunes:** 503 motor ausente/comando no disponible/timeout; 422
MALWARE_DETECTED para archivo detectado; no rebajar proteccion o cambiar politica del SO.
Fuente: [validadores](backend/app/core/file_validation.py).

#### Proveedores: ClamAV

**Para que sirve:** conectar clamd local y exigir resultado limpio/firmas recientes.
**Acceso y requisitos:** Administrador, clamd previamente instalado y autorizado en loopback;
no un host/IP editable ni un servicio instalado al guardar.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Puerto ClamAV loopback | Numero entero | Si | Puerto del servicio local. | 1 a 65535; host loopback fijo; firmas de hasta 1 dia, tolerancia de reloj futuro hasta 5 minutos. | `3310`, solo si coincide con servicio aprobado |
| Timeout (segundos) | Numero entero | Si | Espera de escaneo. | 1 a 8. | `5` |
| Motivo | Area de texto | Si | Auditar configuracion. | 10 a 1000. | `Configurar la conexion loopback al ClamAV autorizado.` |

**Ejemplo guiado:** seleccione ClamAV, Configure puerto/timeout/motivo, Guardar, Probar,
Activacion. La prueba incluye muestra limpia y deteccion esperada de muestra de prueba
antivirus; no solicita subir malware real. **Errores comunes:** 503 clamd/firmas/version
indisponibles o antiguas; no sustituir por StructuralOnly de forma automatica.

#### Proveedores: Solo validacion estructural

**Para que sirve:** comprobar formato cuando el Administrador decide operar sin antivirus.
**Acceso y requisitos:** decision de riesgo propia; no antivirus, no prueba equivalente a
homologacion antimalware. Configurar no tiene parametro tecnico adicional.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Motivo | Area de texto en Configurar | Si | Registrar revision de configuracion vacia. | 10 a 1000; configura `{}`. No activa el modo. | `Preparar la alternativa estructural pendiente de decision expresa de riesgo.` |

**Ejemplo guiado:** seleccione Solo validacion estructural, Configure/motivo, Guardar,
Probar y use el modal de activacion con reautenticacion/riesgo. **Errores comunes:**
interpretar Prueba aprobada como antivirus o no aceptar riesgo; el modo activo muestra
Validada solo en formato (sin antivirus). Comprueba PDF/PNG/JPEG/CSV/XLSX estructuralmente,
no certifica ausencia de contenido malicioso.

#### Proveedores: Probar, Activacion y cambio de motor

**Para que sirve:** separar guardado, evidencia de prueba y uso del proveedor. **Acceso y
requisitos:** Administrador, registro guardado; misma revision probada dentro de 10 minutos
para activar. Al activar un validador se desactivan los otros validadores atomicamente.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Motivo | Area de texto en Probar | Si | Auditar prueba. | 10 a 1000; prueba siempre deja proveedor inactivo. | `Verificar el proveedor local antes de permitir su uso.` |
| Activo | Checkbox en Activacion | Si/No | Autorizar o retirar uso. | true requiere revision actual probada <=10 minutos; false desactiva, no borra configuracion. | Marcar despues de aprobar |
| Acepto el riesgo de permitir archivos sin revision antivirus | Checkbox, solo StructuralOnly | Si/true al activar ese modo | Aceptacion expresa. | Servidor exige true y registra aceptacion inmutable; no aplica a Defender/ClamAV/storage. | Marcar solo con decision autorizada |
| Reconfirmar contrasena actual | Contrasena, solo StructuralOnly | Si al activar ese modo | Reautenticar decision de riesgo. | UI 1 a 128; servidor compara secreto local actual; no requerido al desactivar. | `[TU_CONTRASENA_ACTUAL]` |
| Motivo | Area de texto en Activacion | Si | Auditar cambio y riesgo cuando aplique. | 10 a 1000. | `Activar Defender tras prueba aprobada de la revision actual.` |

**Ejemplo guiado:** Guardar -> Probar -> verificar resultado/estado inactivo -> recargar ->
Activacion/Activo/motivo -> Guardar. Para StructuralOnly agregue riesgo y secreto actual.
**Errores comunes:** 409 prueba vieja/revision distinta; 422 riesgo no aceptado; 401/429
reautenticacion; no regenerar permisos/estado ni forzar proveedor si falla.

#### Boveda: Registrar o reemplazar secreto

**Para que sirve:** guardar secretos cifrados write-only por titular y proposito, no ver su
valor. **Acceso y requisitos:** Administrador, boveda sellada disponible; operacion tecnica
guiada por responsable. El titular no se supone automaticamente usuario humano.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Titular UUID | Texto, solo Registrar | Si | Vincular el secreto al titular tecnico. | UUID canonico de 36 caracteres; usar referencia real autorizada, nunca inventada. En Reemplazar titular es fijo. | UUID real indicado por el responsable del proveedor |
| Proposito | Selector, solo Registrar | Si | Separar uso del secreto. | UI: Copias de seguridad/backup, Almacenamiento privado local/local_storage, ClamAV/clamav, Firma de acceso/jwt_signing, Proteccion de la sesion/csrf, Supervision de salud/health_monitor. API tiene otros propositos, no opciones adicionales en este modal. | Copias de seguridad, solo con instruccion tecnica |
| Nuevo secreto | Contrasena | Si | Valor de nueva version. | 1 a 16384, espacios preservados; no se devuelve ni prellena por GET. Formato funcional depende del consumidor. | `[SECRETO_REAL_APROBADO_PARA_ESTE_PROPOSITO]` |
| Motivo | Area de texto | Si | Auditar registro/reemplazo sin valor. | 10 a 1000; no pide contrasena actual en este modal. | `Reemplazar el secreto del titular tecnico tras su rotacion autorizada.` |

**Ejemplo guiado:** responsable indica titular/proposito; Registrar, capture secreto en
campo oculto/motivo, Guardar; para rotar valor, use Reemplazar en su fila. Revise metadatos,
no busque Mostrar secreto. **Errores comunes:** 503 boveda/sello indisponible; 409 version;
413 lista de metadatos >100 registros; un UUID valido no demuestra titular correcto. No
es un formulario para importar una raiz DPAPI ni reemplazar secretos operativos a ciegas.

#### Boveda: Renovar clave de cifrado

**Para que sirve:** renovar la clave cifradora del proposito y recifrar ultimas versiones;
no cambiar la raiz de instancia ni emitir certificado/firma de release. **Acceso y
requisitos:** Administrador, proposito/clave existentes, boveda disponible, operacion autorizada.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Motivo | Area de texto | Si | Autorizar nueva epoca de cifrado. | 10 a 1000; proposito y epoca se toman de la fila; maximo 100 titulares por operacion. No se solicita una clave nueva como input. | `Renovar la clave de cifrado de copias segun el procedimiento autorizado.` |

**Ejemplo guiado:** confirme el proposito, Renovar clave de cifrado, motivo, Guardar;
revise nueva epoca/recuento. **Errores comunes:** 409 epoca distinta, 404 inexistente,
413 ROTATION_LIMIT_EXCEEDED, 503 boveda. No confundir con reemplazar una API key/token de
proveedor ni con renovar confianza de certificados.

#### Custodia: responsables del cliente

**Para que sirve:** registrar titular y suplente independientes para recuperacion/custodia.
**Acceso y requisitos:** Administrador, instancia existente; datos humanos reales aportados
por cliente, no se inventan ni se precargan. No acredita capacitacion o recuperacion ensayada.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre del titular | Texto | Opcional para guardar; necesario para completo | Responsable primario. | 1 a 160 si informado; vacio ->null. Distinto del suplente tras comparar sin mayusculas/espacios repetidos. | `Ana Ejemplo`, solo como nombre ficticio de practica |
| Contacto del titular | Texto | Igual que anterior | Canal del titular. | 1 a 254; sin validacion email obligatoria; distinto del contacto de suplente normalizado. | `ana@ejemplo.local` |
| Nombre del suplente | Texto | Igual que anterior | Responsable alterno independiente. | 1 a 160; diferente del titular. | `Bruno Ejemplo` |
| Contacto del suplente | Texto | Igual que anterior | Canal alterno. | 1 a 254, diferente del titular. | `bruno@ejemplo.local` |
| Motivo | Area de texto | Si | Auditar designacion. | 10 a 1000; no pide contrasena actual. | `Registrar a los dos custodios independientes designados por el cliente.` |

**Ejemplo guiado:** Editar custodia, capture cuatro datos aprobados y motivo, Guardar;
Contactos completos solo cuando los cuatro estan presentes. **Errores comunes:** 422 mismo
nombre/contacto aunque cambie mayusculas/espaciado; 409 version; dejar vacios permite
guardar incompleto, pero no declarar aceptacion operativa. El autor unico no es un suplente
cliente ficticio ni un custodio inventado.

### 15. Colaboracion y plantillas: /administracion/colaboracion y /plantillas

Cuatro submodulos, visibles segun flags: Campos, Etiquetas, Plantillas y Recurrencia.
La ruta administrativa requiere Administrador. `/plantillas` reutiliza la pagina para
Administrador/Gerente/Lider segun permisos; no da al Gerente permiso de mover/generar tareas.
Fuentes: [pagina](src/app/admin/collaboration.page.ts),
[schemas](backend/app/schemas/collaboration.py), [rutas](backend/app/routers/collaboration.py),
[reglas](backend/app/services/collaboration.py), [campos dinamicos](src/app/operations/collaboration.ts).

#### Campos: Definir campo / Editar campo

**Para que sirve:** definir un dato adicional tipado y su obligatoriedad en planes,
objetivos o tareas. **Acceso y requisitos:** Administrador, Campos personalizados activo,
departamento/etapas activos cuando corresponda. No precarga valores en recursos existentes.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Clave | Texto | Si | Identidad estable de definicion. | 1 a 64, primera letra minuscula, resto minusculas/digitos/guion bajo; inmutable en servidor aunque UI permita editarla. | `folio_expediente` |
| Etiqueta | Texto | Si | Nombre del input futuro. | 1 a 120. | `Folio del expediente` |
| Recurso | Selector | Si | Tipo de recurso. | plan/objective/task; inmutable al existir. | task |
| Tipo | Selector | Si | Tipo de valor. | text, number, date, boolean, select, multi_select, url; inmutable al existir. | text |
| Alcance | Selector | Si | General o departamento. | organization/department; para plan exige organization; inmutable al existir. | department para tarea |
| Departamento | Selector | Si para department | Limitar aplicacion. | Activo existente; nulo en organization; inmutable al existir. | Operaciones de Ejemplo |
| Requerido al crear | Checkbox | Si/No | Obligar valor en nuevas altas. | Solo aplicado con definicion activa; cambiar a requerido no rellena valores. | No mientras se prepara |
| Requerido en etapas de tarea | Selector multiple | No | Exigir valor al llegar a etapas. | Maximo 50 IDs unicos de etapas activas; solo entity_type task, vacio en plan/objective. | En curso, si esta aprobado |
| Activo | Checkbox | Si/No | Habilitar definicion. | Maximo 50 definiciones activas por recurso/alcance/departamento; no borra valores al inactivar. | Marcar |
| Longitud minima de texto | Numero entero opcional | No | Limite inferior de text. | 0 a 2000; solo text; menor o igual a maxima si ambas existen. Dejar vacio para otro tipo. | `1` |
| Longitud maxima de texto | Numero entero opcional | No | Limite superior de text. | 0 a 2000; solo text; por defecto operativo maximo 2000. | `50` |
| Minimo numerico | Numero decimal opcional | No | Limite inferior de number. | Solo number; finito, UI magnitud <100000000000000 y hasta 4 decimales; <= maximo. Vacio en text. | Vacio para folio |
| Maximo numerico | Numero decimal opcional | No | Limite superior de number. | Solo number; misma restriccion UI; >= minimo. | Vacio para folio |
| Motivo | Area de texto | Si | Auditar definicion. | 10 a 2000. | `Definir el folio requerido para identificar expedientes de las tareas.` |

**Ejemplo guiado:** Campo, text/task/department, etiqueta y limites 1-50, activo y motivo;
Guardar ejecuta preflight. Si hay recursos abiertos sin valor, aparece el recuento y
Confirmar requisito; no hay input adicional en esa confirmacion. Cancelar no aplica.
Solo luego se guarda con recuento esperado. Para select/multi_select, prepare primero
opciones antes de volver obligatorio el campo.
**Errores comunes:** 422 restricciones de otro tipo/etapas de plan; 409 identidad inmutable,
limite o CUSTOM_FIELD_PREFLIGHT_REQUIRED_OR_STALE si cambia el impacto. No invente defaults
ni altere capturas finales para completar un dato nuevo.

#### Campos: Agregar opcion / Editar opcion

**Para que sirve:** catalogar valores cerrados de select/multi_select. **Acceso y requisitos:**
Administrador, definicion de seleccion existente y flag Campos personalizados. No es una
lista escrita libremente por quien llena la tarea.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Codigo estable | Texto | Si | Identidad de opcion. | 1 a 64, patron de clave; unico en definicion, inmutable al existir aunque UI deje escribir. | `recibido` |
| Etiqueta | Texto | Si | Opcion visible. | 1 a 120. | `Recibido` |
| Posicion | Numero entero | Si | Orden de opcion. | 0 a 10000. | `10` |
| Activa | Checkbox | Si/No | Disponible para nuevos valores. | Booleano; maximo 50 opciones por campo; archivar explicitamente, no omitir/borrar existentes. | Marcar |
| Motivo | Area de texto | Si | Auditar opcion. | 10 a 2000; repite preflight del campo y confirmacion de impacto si aplica. | `Agregar la opcion Recibido al estado documental de ejemplo.` |

**Ejemplo guiado:** Agregar opcion, codigo/etiqueta/posicion/activa/motivo, Guardar y
confirmar impacto si aparece; repita para otras opciones. **Errores comunes:** codigo
repetido/inmutable, opciones de otro campo, omitir existentes (ARCHIVE_OPTIONS_EXPLICITLY),
version distinta. Una opcion archivada conserva historia y no puede elegirse de nuevo.

#### Etiquetas: Crear / Editar

**Para que sirve:** clasificar recursos autorizados por nombres/colores del catalogo.
**Acceso y requisitos:** Administrador, Etiquetas activo, departamento activo si departamental.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre | Texto | Si | Denominacion de etiqueta. | 1 a 60, texto sin controles no admitidos. | `Revision documental` |
| Alcance | Selector | Si | General o departamento. | organization/department; inmutable. | department |
| Departamento | Selector | Si para department | Limitar seleccion. | Activo existente; nulo para general, inmutable. | Operaciones de Ejemplo |
| Color | Selector | Si | Color semantico del catalogo. | Solo forest, rust, ink, danger; no hexadecimal libre en este formulario. | forest |
| Activa | Checkbox | Si/No | Disponibilidad. | Inactivar archiva para nuevas selecciones, no borra historia. | Marcar |
| Motivo | Area de texto | Si | Auditar etiqueta. | 10 a 2000. | `Crear una etiqueta para identificar revisiones documentales.` |

**Ejemplo guiado:** Etiqueta, complete ejemplos, Guardar; asignela desde Campos y etiquetas
del recurso. **Errores comunes:** 409 IMMUTABLE_SCOPE/version, 422 departamento/color invalido;
crear etiqueta no la asigna automaticamente a todas las tareas.

#### Plantillas: Crear plantilla / Nueva version de plantilla

**Para que sirve:** guardar estructura reutilizable sin generar trabajo todavia. **Acceso y
requisitos:** Plantillas activo y catalogos; Administrador todos los tipos/alcances; Gerente
plan/objective en department; Lider task en su departamento. Cada guardado crea version
nueva, conserva las anteriores; un cambio no actualiza recursos ya instanciados.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre de plantilla | Texto | Si | Identificar modelo. | 1 a 120. | `Revision documental semanal` |
| Recurso | Selector | Si | Tipo raiz. | plan/objective/task segun rol; tipo inmutable al existir. | task para Lider |
| Alcance | Selector | Si | Disponibilidad. | Admin organization/department; otros solo department autorizado; inmutable. | department |
| Departamento | Selector | Si para department | Contexto autorizado. | Activo; Lider solo propio; inmutable. | Operaciones de Ejemplo |
| Activa | Checkbox | Si/No | Permitir usar la version. | Debe estar activa para previsualizar/instanciar; no hay boton Publicar adicional. | Marcar tras revisar |
| Titulo del recurso nuevo | Texto | Si | Titulo que se copiara. | 1 a 200. | `Revisar expediente documental` |
| Descripcion | Area de texto | No en UI | Describir trabajo nuevo. | Maximo 10000; UI envia vacio si no se informa. | `Verificar la integridad del expediente y registrar observaciones.` |
| Horizonte | Selector | Si en UI | Clasificacion del nodo. | Codigo de horizonte activo; un nodo task tambien lo almacena en plantilla, aunque tarea no tiene horizonte propio. | custom |
| Prioridad de tarea | Selector | No | Prioridad del nodo tarea. | Prioridad activa; si task y nula, servicio resuelve normal; no asigna prioridad al plan. | Normal |
| Duracion inclusiva en dias | Numero entero | Si | Largo de nodos estructurales. | 1 a 36600; al instanciar raiz se elige intervalo explicitamente; hijos deben caber. | `5` |
| Motivo | Area de texto | Si | Auditar version. | 10 a 2000. | `Crear una plantilla revisada para el trabajo documental recurrente.` |

**Ejemplo guiado:** cree tarea departamental con prioridad Normal/duracion 5, activa;
Guardar crea v1. Editar plantilla abre Nueva version; revise y guarde v2, sin reescribir v1.
**Errores comunes:** 403 por tipo/alcance de rol; 409 TEMPLATE_IMMUTABLE_SCOPE/version;
413 payload >65536 bytes o >100 nodos plan/objective/task; jerarquia invalida. Gerente no
puede instanciar tareas internas de una plantilla mediante su permiso de planificacion.

#### Plantillas: Agregar estructura

**Para que sirve:** agregar hijos, generando otra version de la plantilla. **Acceso y
requisitos:** misma autorizacion de escritura; jerarquia plan -> objetivos -> tareas -> subtareas.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tipo | Selector | Si | Elegir hijo. | Plan: objective y task cuando ya hay objetivos; objective: task; task: subtask. | subtask en plantilla de tarea |
| Objetivo padre de tarea | Selector, si plan ya contiene objetivos | Si al agregar task a plan | Elegir el padre dentro de la plantilla. | Indice interno enviado por UI; no pegar UUID. No se usa al agregar objective. | Objetivo documental existente |
| Titulo | Texto | Si | Nombre del hijo. | 1 a 200. | `Verificar documentos obligatorios` |
| Desplazamiento desde inicio del padre | Numero entero | Si | Inicio relativo. | 0 a 36600; fecha hija debe caber en padre. | `0` |
| Duracion inclusiva en dias | Numero entero | Si | Periodo del hijo. | 1 a 36600; fin = inicio + duracion - 1; no exceder padre. | `2` |
| Horizonte | Selector | Si en UI | Clasificacion de hijo no subtarea. | annual/semiannual/quarterly/monthly/custom; se solicita tambien para subtask pero no se incluye en su payload. | custom |
| Motivo | Area de texto | Si | Auditar version estructural. | 10 a 2000. | `Agregar la verificacion inicial como subtarea de la plantilla.` |

**Ejemplo guiado:** Estructura, subtask, titulo/desplazamiento 0/duracion 2/Horizonte custom,
Guardar; revise contenido de nueva version. **Errores comunes:** hijo sin padre, jerarquia
incompatible, fechas relativas fuera de duracion al previsualizar; maximo 50 objetivos/50
tareas por nodo y 100 subtareas por tarea en esquema, sujeto ademas al limite de payload.
No hay control de quitar/editar un hijo individual en este modal: agrega estructura, no un
editor arbol completo ni JSON libre.

#### Plantillas: Contexto de campos y etiquetas / Valores de plantilla

**Para que sirve:** guardar metadatos de recursos futuros. **Acceso y requisitos:** flags
Campos personalizados/Etiquetas, plantilla autorizada; no se inventan definiciones. Para
una plantilla no-plan sin departamento se pide primero Contexto de campos y etiquetas.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Departamento | Selector en Contexto de campos y etiquetas | Si cuando aparece | Resolver definiciones aplicables. | Departamento autorizado; modal solo consulta contexto, no cambia alcance de plantilla. | Operaciones de Ejemplo |
| [Etiqueta] · Texto | Input dinamico de texto | Segun definicion | Valor text. | Min/max definidos; techo 2000, texto sin NUL. | Folio de ejemplo `EXP-001` |
| [Etiqueta] · Numero | Input dinamico decimal | Segun definicion | Valor number. | Numero finito, magnitud <100000000000000, hasta 4 decimales y min/max configurados; no cadena con comas. | `12.5` |
| [Etiqueta] · Fecha | Fecha dinamica | Segun definicion | Valor date. | Fecha ISO civil real. | `2027-01-04` |
| [Etiqueta] · Si o no | Checkbox dinamico | Segun definicion | Valor boolean. | True/false; false es valor, no ausencia. | Marcar si corresponde |
| [Etiqueta] · Opcion | Selector dinamico | Segun definicion | Un valor cerrado. | Una opcion activa de su definicion; UUID enviado automaticamente, no texto de codigo. | Recibido |
| [Etiqueta] · Varias opciones | Selector multiple dinamico | Segun definicion | Varios valores cerrados. | 1 a 50 activos/unicos cuando se informa; vacio no aporta valor obligatorio. | Recibido y Revisado, si definidos |
| [Etiqueta] · Direccion web | Texto dinamico | Segun definicion | Valor url. | UI HTTPS sin espacios; servidor <=2048, HTTPS/host, sin credenciales, backslash, espacios/controles; puerto 1 a 65535 si existe. | `https://documentos.ejemplo.local/expediente/EXP-001` |
| Etiquetas | Selector multiple | No | Etiquetas futuras. | Hasta 100 unicas, activas/aplicables; no nombres libres. | Revision documental |
| Motivo | Area de texto en Valores de plantilla | Si | Auditar otra version. | 10 a 2000; no en el modal previo solo de contexto. | `Guardar los valores de ejemplo para la plantilla documental.` |

Los nombres entre corchetes son patrones de **un input por definicion**, no campos
literales que se escriben; la etiqueta concreta depende del catalogo autorizado.
**Ejemplo guiado:** Valores de plantilla, resuelva contexto si se pide, complete campos
requeridos y etiquetas, Guardar; revise nueva version. **Errores comunes:** tipo incorrecto,
opcion archivada/no aplicable, valor requerido ausente, 409 version. No precarga identidad
de responsable ni permite ampliar alcance mediante un valor.

#### Plantillas: Vista previa y Crear recursos

**Para que sirve:** revisar fechas/vinculos antes de crear registros nuevos. **Acceso y
requisitos:** plantilla activa, configuracion operativa completa; Admin/Gerente para raiz
plan/objective y Admin/Lider para task; generar una tarea interna exige Admin/Lider.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Inicio | Fecha | Si | Inicio raiz nuevo. | ISO real, <= Fin; contencion en padre si existe. | `2027-01-04` |
| Fin inclusivo | Fecha | Si | Fin raiz elegido. | ISO real >=inicio; hijos/subtareas calculados deben caber. | `2027-01-08` |
| Horizonte | Selector | Si | Horizonte del nuevo intervalo. | Horizonte activo, cinco codigos oficiales. | Personalizado |
| Plan padre | Selector, raiz objective | Si para objective | Plan existente. | No cerrado; periodo contiene objetivo; version del plan automatica. | Plan de ejemplo autorizado |
| Objetivo padre | Selector, raiz task | Si para task | Objetivo existente. | Plan activo; periodo/departamento coinciden con tarea. | Objetivo documental autorizado |
| Activar plan nuevo | Checkbox, raiz plan | Si cuando contiene tareas | Crear plan activo en la misma operacion. | Si contiene tareas, true obligatorio; sin tareas puede ser borrador. | Marcar solo con autorizacion de activar |
| [Titulo de objetivo] · Departamento | Selector repetido por objetivo | Si por nodo | Vincular cada objetivo nuevo. | Activo, alcance de plantilla/usuario; bindings unicos. | Operaciones de Ejemplo |
| [Titulo de tarea] · Departamento | Selector repetido por tarea | Si por nodo | Contexto de cada tarea nueva. | Activo y coincidente con objetivo padre. | Operaciones de Ejemplo |
| [Titulo de tarea] · Responsable | Selector repetido por tarea | Si por nodo | Persona asignada. | Usuario activo no Gerente, mismo departamento; no campos de persona para subtarea. | Luz Ejemplo |
| Motivo | Area de texto | Si | Auditar nueva instancia. | 10 a 2000. | `Crear el trabajo documental autorizado desde la version revisada.` |

**Ejemplo guiado:** Usar plantilla, complete intervalo/parent/contextos, Guardar realiza
preview; revise recuento del segundo modal Crear N recursos nuevos y pulse Crear recursos
o Cancelar. Ese segundo modal no tiene inputs. La confirmacion vuelve a validar y crea
atomicamente; no es duplicacion silenciosa por preview. **Errores comunes:** 422 fechas
fuera de padre/bindings faltantes/sobrantes/plan no activo; 409 version o plantilla inactiva;
403 tipo/alcance; no basta aceptar preview para evitar validacion final.

#### Recurrencia: actores tecnicos

**Para que sirve:** delegar generacion acotada sin una cuenta humana usada como robot.
**Acceso y requisitos:** Administrador, Repeticiones; departamentos activos. Lider puede
seleccionar actores activos aprobados para su departamento, no editarlos.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre | Texto | Si | Identificar actor. | 1 a 120. | `Generador documental de ejemplo` |
| Departamentos aprobados | Selector multiple | Si | Delimitar delegacion. | 1 a 100 unicos y activos. | Operaciones de Ejemplo |
| Acciones aprobadas | Selector multiple | Si | Acciones tecnicas permitidas. | En esta UI tasks:create y subtasks:create; esquema comun tambien admite notifications:dispatch, pero no es opcion de este modal. Unicos. | tasks:create y subtasks:create si plantilla contiene subtareas |
| Activo | Checkbox | Si/No | Habilitar/revocar delegacion. | Cambiar incrementa version de credencial del actor; no emite API key. | Marcar |
| Motivo | Area de texto | Si | Auditar delegacion. | 10 a 2000. | `Autorizar la generacion limitada de tareas documentales del departamento.` |

**Ejemplo guiado:** Actor tecnico, complete y guarde; despues seleccione en Programacion.
**Errores comunes:** departamentos no activos/duplicados, acciones duplicadas, 409 version;
no da privilegios SQL ni autoriza tareas de otros departamentos.

#### Recurrencia: Objetivo de programacion / Crear o editar programacion

**Para que sirve:** acordar un calendario finito de tareas nuevas. **Acceso y requisitos:**
Admin/Lider, Repeticiones + Plantillas + Calendario laboral; objetivo/plan activo, plantilla
activa de tarea, propietario A/L y actor/responsable/departamento aprobados.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Objetivo | Selector en primer modal | Si en alta | Contexto de programacion. | Objetivo autorizado en plan activo; al editar se conserva el objetivo seleccionado. No pide motivo en el primer modal. | Objetivo documental |
| Version de plantilla de tarea | Selector | Si | Estructura exacta que se repetira. | Solo versiones actuales de plantillas task activas ofrecidas; se conserva ID/version, no se cambia automaticamente a la ultima. | Revision documental semanal v1 |
| Propietario A/L | Selector | Si | Responsable humano de la delegacion. | Admin/Lider activo; Lider solo el mismo usuario y departamento del objetivo. Catalogo de usuarios puede no mostrar un Admin sin departamento. | Luz Ejemplo, Lider |
| Responsable de tarea | Selector | Si | Asignacion de cada nueva tarea. | Activo, no gerente, mismo departamento del objetivo. | Colaborador del departamento |
| Actor tecnico aprobado | Selector | Si | Ejecutor delegado. | Activo, tasks:create y departamento aprobados; subtasks:create tambien si hay subtareas. | Generador documental de ejemplo |
| Calendario · [zona oficial] | Selector de contexto | Si | Fotografia de jornada/festivos. | Calendario efectivo del objetivo; snapshot de version/zona/jornada/festivos, no calendario arbitrario. | Jornada institucional del contexto |
| Frecuencia | Selector | Si | Periodicidad. | daily, weekly, monthly, yearly; fecha inicial fija dia/mes para mensuales/anuales. | weekly |
| Intervalo | Numero entero | Si | Cada cuantos periodos. | 1 a 366. | `1` |
| Primera fecha | Fecha | Si | Primera ocurrencia nominal. | ISO real; debe producir tareas dentro del contexto autorizado al ejecutarse. | `2027-01-04` |
| Fecha final excluyente de cantidad | Fecha opcional | Una de las dos formas de limite | Limitar por dia final. | Fecha >=primera; el nombre excluyente significa no combinar con cantidad, no excluir el dia final nominal. | `2027-03-29` o vacio si cantidad |
| Cantidad excluyente de fecha final | Numero entero opcional | Una de las dos formas de limite | Limitar por ocurrencias nominales. | 1 a 1000; informar exactamente cantidad o fecha final, nunca ambas ni ninguna. Incluye ocurrencias omitidas por politica. | `8`, dejando fecha final vacia |
| Dia inexistente | Selector | Si | Gestionar 29/30/31 inexistente. | skip omite; last_day ajusta al ultimo dia del mes. | skip |
| Dia no laboral | Selector | Si | Tratar festivos/jornada. | keep conserva, skip omite, next mueve al siguiente laboral, previous al anterior; busqueda acotada a 366 dias. | next |
| Ocurrencias vencidas | Selector | Si | Gestionar ocurrencias pasadas. | skip omite, catch_up recupera dentro de limites; no inventa nueva fecha original de trabajo existente. | skip |
| Habilitada | Checkbox, solo Editar | Si/No | Permitir ejecucion futura. | Alta siempre enabled=false; despues Editar puede habilitar. Propietario inmutable y reglas usadas no modificables tras ocurrencias. | Marcar solo despues de revisar |
| Motivo | Area de texto del segundo modal | Si | Auditar regla/estado. | 10 a 2000. | `Crear ocho revisiones semanales con calendario y delegacion aprobados.` |

**Ejemplo guiado:** Programacion, objetivo, confirme; complete semanal/intervalo 1/8
ocurrencias con fecha final vacia y politicas; Guardar crea deshabilitada. Revise todos los
datos; Editar programacion, Habilitada y motivo, Guardar. No hay prueba de proveedor
adicional de esta regla; no instala daemon al habilitar. **Errores comunes:** 422 ambas
formas de limite, propietario/actor/calendario no valido o alta enabled=true; 409 regla
usada/propietario inmutable. Deshabilitar sin cambiar regla conserva historia/snapshot.

#### Recurrencia: Ejecutar programacion

**Para que sirve:** procesar una pasada acotada hasta fecha ya alcanzada. **Acceso y
requisitos:** Admin/Lider en alcance, programacion habilitada y contexto/actor/plantilla
todavia validos; no se generan futuras ocurrencias por elegir una fecha adelantada.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Ejecutar hasta fecha | Fecha | Si | Corte nominal de procesamiento. | ISO real, <= hoy en zona oficial guardada; no corte futuro. | Fecha de hoy, solo cuando ya haya ocurrido |
| Maximo de ocurrencias | Numero entero | Si | Acotar pasada. | 1 a 100; clave idempotente UUID generada internamente por apertura de modal. | `10` |
| Motivo | Area de texto | Si | Auditar ejecucion. | 10 a 2000. | `Procesar las ocurrencias autorizadas que ya alcanzaron su fecha.` |

**Ejemplo guiado:** Ejecutar hasta fecha, corte no futuro/maximo 10/motivo, Guardar;
revise estado y recursos generados; recargue antes de otra pasada autorizada. **Errores
comunes:** 422 RECURRENCE_FUTURE_RUN; 409 version/idempotency reutilizada con otro contenido;
contexto revocado/invalido pausa/impide generar. No altere regla utilizada para fingir
otra fecha ni interprete una programacion habilitada como servicio operativo instalado.

### 16. Notificaciones administrativas: /administracion/notificaciones

Tres pestanas: Conectores, Reglas y Actores tecnicos. Fuentes:
[pagina](src/app/admin/notifications.page.ts), [schema](backend/app/schemas/notifications.py),
[reglas](backend/app/services/notifications.py), [transportes](backend/app/core/notifications.py),
[worker](backend/app/services/notification_worker.py).

#### Conectores: elegir proveedor y configuracion comun

**Para que sirve:** aprobar un destino de avisos sin enviar datos de negocio. **Acceso y
requisitos:** Administrador, Notificaciones + Integraciones para conectar; Correo o
Mensajeria corporativa adicionales para probar/activar su canal. Boveda disponible.

Primer modal Proveedor del conector tiene solo un input:

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Proveedor | Selector | Si | Elegir formulario SMTP/Slack/Teams/Telegram. | smtp/slack/teams/telegram; no modifica nada al confirmar este primer modal. Tipo inmutable una vez creado. | smtp |

Confirmar abre Crear conector [proveedor]. Editar abre directamente su formulario. Los
inputs comunes siguientes aparecen para **cada proveedor**, ademas de los especificos.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre | Texto | Si | Identificar conector. | 1 a 120. | `Correo institucional de ejemplo` |
| Alcance | Selector | Si | Organizacion/departamento. | organization/department; guardar valida departamento y retira activacion anterior. | department |
| Departamento | Selector | Si para department | Limitar destinatarios del conector. | Activo existente; nulo para organization. | Operaciones de Ejemplo |
| Hostname aprobado | Texto | Si | Host TLS/DNS. | 2 a 253 por patron: minusculas/digitos, puntos/guiones internos, primer/ultimo alfanumericos; host/IP aprobados exactamente. | `smtp.ejemplo.local`, solo si realmente aprobado |
| Direcciones IP aprobadas | Area de texto | Si | Lista DNS permitida. | Una IP por linea; UI <=800 caracteres, 1 a 16 unicas; sin loopback/link-local/multicast/unspecified/reserved/IPv4 mapeada en IPv6. Publicas en chat; SMTP privadas solo aprobadas. | [IP exacta aprobada por redes] |
| Tiempo de conexion (s) | Numero entero | Si | Timeout de conexion. | 1 a 10. | `5` |
| Tiempo de lectura (s) | Numero entero | Si | Timeout de respuesta. | 1 a 15. | `10` |
| Intentos por minuto | Numero entero | Si | Rate del conector. | 1 a 1000; no supera otras restricciones del proveedor. | `10` |
| Apruebo expresamente este destino y su audiencia | Checkbox | Si para probar/activar | Consentimiento de audiencia. | False puede guardarse pero impide prueba/activacion; no aprueba todo Internet. | Marcar solo con autorizacion exacta |
| Contrasena actual | Password | Si | Reautenticar Administrador. | 1 a 128, exacta, solo en UI privada; no se copia a ejemplo. | [Contrasena actual del Administrador] |
| Motivo | Area de texto | Si | Auditar revision. | 10 a 1000. | `Registrar el destino y audiencia aprobados del correo institucional.` |

**Ejemplo guiado:** elija proveedor, complete datos comunes y sus inputs especificos;
Guardar deja inactivo y elimina prueba vigente. Luego Probar, revisar resultado y Activar
en <=10 minutos, sin modificar configuracion entre ambos. **Errores comunes:** 422 IPs,
scope o credencial requerida; 409 tipo/version; DNS fuera de lista/TLS incorrecto no se
resuelve ampliando redes sin aprobacion. No se solicita token en un input publico ni GET.

#### Conector SMTP: inputs adicionales

**Para que sirve:** correo con TLS implicito o STARTTLS. **Acceso y requisitos:** los del
conector comun; servidor remitente/destinatario acordados. No existe SMTP sin TLS en UI.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Puerto TLS | Numero entero | Si | Puerto SMTP aprobado. | 1 a 65535; debe corresponder a proteccion del servicio, no se deduce de ejemplo. | `587` solo para STARTTLS aprobado |
| Proteccion | Selector | Si | Tipo TLS. | tls o starttls; verifica certificado/hostname. | starttls |
| Autenticacion | Selector | Si | Exigir credencial SMTP. | none/login; no es rol de OCOTE. | login |
| Usuario SMTP | Texto | Si con login | Identidad del proveedor. | 1 a 254; al elegir none se envia null. | [Usuario SMTP aprobado] |
| Correo remitente | Email | Si | Direccion de salida. | 3 a 254, email ASCII exacto sin CR/LF/NUL. | `avisos@ejemplo.local`, ilustrativo |
| Nombre remitente | Texto | Si | Nombre del remitente. | 1 a 120, sin CR/LF/NUL. | `Avisos OCOTE de ejemplo` |
| Destinatario de prueba aprobado | Email | Si | Unico destino de prueba SMTP. | 3 a 254, email ASCII exacto; debe igualar Destino exacto aprobado al probar. | [Correo de prueba autorizado] |
| Apruebo este host y estas IP privadas SMTP | Checkbox | Si para IPs privadas | Excepcion privada explicita. | No permite loopback ni otras IPs prohibidas; no aplica a Slack/Teams/Telegram. | Marcar solo si son IPs privadas aprobadas |
| Credencial SMTP | Password | Si para login sin secreto previo | Secreto write-only. | UI permite omitir, servidor exige si login y no existe; 1 a 16384. Vacio en edicion conserva el secreto, no lo revela. | [Credencial SMTP introducida directamente] |

**Ejemplo guiado:** complete los inputs comunes + Puerto/STARTTLS/login/usuario/remitente/
destinatario/credencial, Guardar; use el flujo de prueba del apartado siguiente.
**Errores comunes:** autenticar login sin secreto, none con usuario no nulo, IP privada sin
aprobacion, puerto TLS distinto del servicio; no reducir TLS para probar.

#### Slack, Teams y Telegram: inputs adicionales

**Para que sirve:** avisos genericos a una audiencia corporativa aprobada. **Acceso y
requisitos:** datos comunes y Mensajeria corporativa; HTTPS publico y DNS fijado.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Audiencia del webhook aprobada | Texto, Slack/Teams | Si | Describir audiencia del webhook. | 1 a 200, sin CR/LF/NUL; exactamente igual al destino confirmado en Probar; la URL secreta contiene el destino tecnico. | `Canal de pruebas autorizado de Operaciones` |
| URL privada del webhook | Password, Slack/Teams | Si al crear; opcional al editar | Secreto del proveedor. | UI 1 a 16384; transporte <=2048, HTTPS/host aprobado/443/ruta, sin usuario/password/fragmento/CR/LF/NUL. Slack hooks.slack.com y ruta /services/, sin query; Teams sufijos permitidos. Vacio conserva al editar. | [URL privada introducida solo aqui] |
| Chat ID o canal aprobado | Texto, Telegram | Si | Destino del bot. | 1 a 200; ID numerico hasta 20 digitos con signo negativo opcional o @nombre de 5 a 64 alfanumericos/guion bajo. | [Chat ID autorizado] |
| Token del bot | Password, Telegram | Si al crear; opcional al editar | Secreto del bot. | Patron tecnico 5 a 20 digitos, dos puntos y 20 a 128 alfanumericos/guion bajo/guion; no copiar al manual. | [Token introducido directamente] |

Slack requiere `hooks.slack.com`; Telegram `api.telegram.org`; Teams un host terminado en
`.webhook.office.com`, `.logic.azure.com` o `.api.powerplatform.com`. Todas sus IPs son
globales; no hay checkbox de excepcion privada para chat.
**Ejemplo guiado:** proveedor, comunes + audiencia/token o URL secreta, Guardar inactivo;
Probar exactamente audiencia acordada, Activar tras resultado aprobado. **Errores comunes:**
URL/host distinto, bot sin acceso al chat, IP no publica, secreto ausente/incorrecto. Un
aviso externo dice que hay notificacion; no publica titulo/descripcion de tarea al canal.

#### Probar / Activar / Desactivar / Historial de pruebas

**Para que sirve:** comprobar destino con mensaje sintetico y habilitar la revision exacta.
**Acceso y requisitos:** Administrador, flags del canal, credencial/red validas; autorizacion
explicita para enviar. Probar hace un envio real si se ejecuta contra proveedor real.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Destino exacto aprobado | Texto en Probar | Si | Confirmar destinatario/audiencia. | 1 a 254, igual a test_recipient SMTP o destination chat guardado; no otro destinatario. | [Mismo destino aprobado guardado] |
| Confirmo el envio sintetico a este destino y audiencia | Checkbox en Probar | Si, true | Consentir ese envio. | Literal true, ademas de audiencia aprobada en configuracion. | Marcar solo con autorizacion |
| Contrasena actual | Password en los tres modales | Si | Reautenticar prueba/activacion/desactivacion. | 1 a 128 exacta. | [Contrasena actual] |
| Motivo | Area de texto en los tres modales | Si | Auditar accion. | 10 a 1000. | `Probar el destino sintetico expresamente aprobado para este conector.` |

Activar/Desactivar no tienen mas inputs; version/revision se envian automaticamente.
**Ejemplo guiado:** Probar, destino/confirmacion/password/motivo, Guardar; revise Aprobada o
Fallida y conector inactivo. Si aprobada, Activar/password/motivo en <=10 minutos y sin
editar; Desactivar solicita password/motivo, conserva historial. Historial de pruebas es
lectura de estado/codigo/latencia/instante, sin filtros ni formulario de reparacion.
**Errores comunes:** 422 consentimiento/destino; 429 rate; 409 cambio durante prueba o
FRESH_VERIFICATION_REQUIRED. Fallo mantiene inactivo; no hay fallback ni activacion por
haber pulsado Probar.

#### Reglas y umbrales

**Para que sirve:** decidir que evento avisa a quien y por que canales. **Acceso y
requisitos:** Administrador, Notificaciones. Destinatario debe seguir activo/en alcance,
preferencia personal opt-in y canal coincidente; conectar no basta para emitir avisos.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre | Texto | Si | Identificar regla. | 1 a 120. | `Avisar asignacion documental` |
| Departamento | Selector | No | Regla general o departamental. | Nulo general; activo existente cuando seleccionado. | Operaciones de Ejemplo |
| Evento | Selector traducido | Si | Disparador. | assignment, mention, upcoming_due, overdue, due_date_request, due_date_decision, impediment, evaluation_finalized. | Asignacion |
| Destinatarios | Selector | Si | Categoria de persona. | assignee, mentioned, requester, department_leaders, admins, evaluator. Elegir coherente con evento; no existen receptores se omite, no se inventan. | assignee |
| Canales | Selector multiple | Si | Bandeja/correo/mensajeria. | 1 a 3 unicos: in_app/email/messaging; interseccion con preferencias y flags al despachar. | Bandeja privada |
| Conectores explicitos | Selector multiple | Si para cada canal externo | Destinos acordados. | Maximo 20 unicos; exactamente cubren canales externos; conector departamental debe igualar depto de regla. Conector SMTP=email, chat=messaging. | Vacio con solo in_app |
| Umbral (dias) | Numero entero | Si para proximos/vencidos | Distancia a vencimiento. | 0 a 365; solo upcoming_due/overdue, UI envia null para otros eventos. | Vacio para asignacion |
| Base del calendario | Selector | Si | Naturales/habiles del umbral. | natural/business; business exige Calendario laboral efectivo al calcular. | natural |
| Vigencia maxima (horas) | Numero entero | Si | Caducidad de aviso. | 1 a 720. | `24` |
| Intentos maximos | Numero entero | Si | Reintentos de entrega. | 1 a 10. | `3` |
| Espera inicial (s) | Numero entero | Si | Backoff inicial. | 5 a 300. | `30` |
| Habilitada | Checkbox | Si/No | Regla operativa. | Booleano; no instala/inicia worker ni precarga preferencias. | Marcar tras revision |
| Contrasena actual | Password | Si | Reautenticar Administrador. | 1 a 128 exacta. | [Contrasena actual] |
| Motivo | Area de texto | Si | Auditar regla. | 10 a 1000. | `Avisar las nuevas asignaciones a sus responsables en bandeja privada.` |

**Ejemplo guiado:** Regla, Asignacion/assignee/Bandeja/sin conectores/umbral vacio/natural,
24h/3 intentos/30s/habilitada/password/motivo, Guardar. Destinatario configura preferencias
propias del Bloque 0. **Errores comunes:** 422 canal sin conector/scope distinto/duplicados,
umbral con evento no temporal, 409 version. No hay boton Probar/Activar de regla: Habilitada
en formulario es el estado; no equipare guardado con entrega ya ejecutada.

#### Actores tecnicos: permisos del worker

**Para que sirve:** autorizar despacho acotado por departamento. **Acceso y requisitos:**
Administrador, Notificaciones; worker runtime y proveedores no se instalan por este modal.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre | Texto | Si | Identificar actor. | 1 a 120. | `Despachador de avisos de ejemplo` |
| Departamentos aprobados | Selector multiple | Si | Alcance del despacho. | 1 a 100 unicos/activos. | Operaciones de Ejemplo |
| Acciones aprobadas | Selector multiple | Si | Delegacion explicita. | 1 a 3 unicas: notifications:dispatch/tasks:create/subtasks:create; para worker avisos requiere notifications:dispatch. | notifications:dispatch |
| Activo | Checkbox | Si/No | Delegacion vigente/revocada. | Booleano; revocacion impide nuevas acciones del actor. | Marcar |
| Contrasena actual | Password | Si | Reautenticar. | 1 a 128 exacta. | [Contrasena actual] |
| Motivo | Area de texto | Si | Auditar delegacion. | 10 a 1000 por formulario reautenticado. | `Delegar solo el despacho de avisos aprobados del departamento.` |

**Ejemplo guiado:** cree actor con notifications:dispatch y departamento, Guardar; tecnico
autorizado configura su ejecucion fuera de este formulario. **Errores comunes:** actor
inactivo/sin scope de despacho, departamento no aprobado, version; no se pega token ni
secreto de superusuario, y el Administrador sigue responsable de audiencia y proveedores.

### 17. Integraciones: /administracion/integraciones

**Para que sirve:** identidad externa, trazabilidad Git, delegacion tecnica y avisos
salientes. **Acceso y requisitos:** Administrador + Integraciones; cada conector exige
SSO, DevOps o Webhooks salientes. Actores tecnicos/API Keys requieren API keys;
Identidades SSO; Suscripciones/Entregas Webhooks salientes. No es permiso general de
sincronizar datos ni acceso administrativo SQL. Fuentes:
[pagina](src/app/admin/integrations.page.ts), [schema](backend/app/schemas/integrations.py),
[reglas](backend/app/services/integrations.py), [SSO](backend/app/services/federation.py),
[API keys](backend/app/core/integration_security.py), [webhooks](backend/app/services/outgoing_webhooks.py).

#### Conectores: proveedor, identidad y destinos de red

**Para que sirve:** guardar una revision aprobable. **Acceso y requisitos:** los anteriores,
boveda disponible, endpoint/CA/IPs y audiencia autorizados. No se usa token de una sesion
humana OCOTE como credencial del proveedor.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Proveedor | Selector en primer modal | Si | Elegir formulario. | oidc/saml/ldap/github/gitlab/outgoing_webhook solo si flag correspondiente; confirmar abre otro modal y no guarda. Tipo inmutable al existir. | OIDC si autorizado |
| Nombre | Texto en Crear/Editar | Si | Identificar conector. | 1 a 120. | `Identidad institucional de ejemplo` |
| Alcance | Selector | Si | General/departamental. | organization/department; guardar valida alcance. | Organizacion |
| Departamento | Selector | Si para department | Delimitar integracion. | Activo existente; nulo para organization. | Operaciones de Ejemplo |
| Administrador local de emergencia | Selector, OIDC/SAML/LDAP | Si | Cuenta local independiente del SSO. | Admin activo; prueba exige su password; debe seguir disponible al activar. | [Administrador local autorizado] |
| Ventana de revocacion (s) | Numero entero, OIDC/SAML/LDAP | Si | Limite de sesion federada. | 30 a 3600; se confirma en prueba. | `300` |
| Contrasena local actual | Password en Crear/Editar | Si | Reautenticar operador. | 1 a 128 exacta. | [Contrasena local actual] |
| Motivo | Area de texto en Crear/Editar | Si | Auditar revision. | 10 a 1000. | `Registrar el proveedor y destinos aprobados de identidad institucional.` |

Cada destino de red tiene **sus propios nueve inputs**, con el prefijo de pantalla
exacto indicado debajo. No comparta automaticamente las IPs o CA de otro host.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Destino]: URL HTTPS exacta | Texto | Si excepto Directorio LDAP, donde no existe | Endpoint exacto. | 9 a 2048; HTTPS/host, puerto omitido o 443; sin credenciales/query/fragmento/espacios/controles/backslash/traversal . o .. incluso codificado; host igual a Hostname TLS. | [URL exacta aprobada] |
| [Destino]: Hostname TLS | Texto | Si por destino | Host TLS/DNS. | <=253, minusculas, contiene punto, no IP ni punto final; patron alfanumerico/puntos/guiones; coincide con URL. | [Hostname aprobado] |
| [Destino]: Direcciones IP aprobadas | Area de texto | Si por destino | DNS permitido. | UI <=1000 caracteres; una por linea, 1 a 16 unicas/validas; sin loopback/link-local/multicast/reservadas/IPs inseguras. | [Lista exacta aprobada] |
| [Destino]: CA publica PEM | Area de texto | No | Confianza especifica. | Hasta 65536, 1 a 10 certificados publicos X509 PEM si informado; nunca PRIVATE KEY. Vacio usa confianza predeterminada, no desactiva TLS. | [CA publica aprobada, si necesaria] |
| [Destino]: Conexion (s) | Numero entero | Si por destino | Timeout conexion. | 1 a 10. | `5` |
| [Destino]: Lectura (s) | Numero entero | Si por destino | Timeout respuesta. | 1 a 15. | `10` |
| [Destino]: Solicitudes por minuto | Numero entero | Si por destino | Rate del endpoint. | 1 a 1000. | `10` |
| [Destino]: Apruebo este destino privado | Checkbox | Si para IPs no globales admitidas | Excepcion privada exacta. | No abre loopback ni IPs prohibidas; no habilita HTTP/TLS inseguro. | Solo con autorizacion de redes |
| [Destino]: Apruebo este destino y audiencia | Checkbox | Si, true | Consentir destino. | UI exige true para todos al guardar; servidor vuelve a verificar al probar/activar. | Solo con audiencia aprobada |

Aplicacion **individual** de la tabla anterior:

- OIDC: Autorizacion: URL HTTPS exacta/Hostname TLS/Direcciones IP aprobadas/CA publica
	PEM/Conexion (s)/Lectura (s)/Solicitudes por minuto/Apruebo este destino privado/Apruebo
	este destino y audiencia; repite esos nueve inputs para Tokens y otros nueve para JWKS.
- SAML: los nueve inputs con prefijo SSO.
- LDAP: Directorio: Hostname TLS/Direcciones IP aprobadas/CA publica PEM/Conexion (s)/
	Lectura (s)/Solicitudes por minuto/Apruebo este destino privado/Apruebo este destino y
	audiencia. Son ocho; no tiene URL HTTPS exacta, usa Puerto TLS y Proteccion propios.
- GitHub/GitLab: nueve inputs con prefijo API.
- Webhook saliente: nueve inputs con prefijo Webhook.

**Ejemplo guiado:** proveedor, comunes y cada destino suyo, inputs especificos, Guardar
inactivo. Cambio real de config/secreto invalida prueba/desactiva; guardar sin cambios
puede ser no-op. **Errores comunes:** 422 URL/CA/IP/audiencia/secreto, 409 tipo/version;
certificado cargado aqui no es confianza global instalada en Windows.

#### OIDC: inputs propios

**Para que sirve:** entrada federada con identidad verificada. **Acceso y requisitos:**
SSO/Integraciones, emergencia local y tres destinos aprobados; cliente registrado.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Issuer HTTPS exacto | Texto | Si | Emisor esperado. | 9 a 512, HTTPS valido/exacto sin componentes peligrosos. | [Issuer aprobado] |
| Client ID | Texto | Si | Cliente registrado. | 1 a 254. | [Client ID aprobado] |
| Autenticacion del cliente | Selector | Si | Metodo de intercambio. | client_secret_basic/client_secret_post/none. | Client secret basic si registrado asi |
| Client secret | Password | Si para metodo secret sin secreto previo | Credencial del cliente. | 1 a 16384; none puede omitirse; vacio en edicion conserva secreto. | [Secret introducido directamente] |

**Ejemplo guiado:** comunes + Autorizacion/Tokens/JWKS + issuer/client/method/secret,
Guardar; Probar redirige al proveedor y se completa retorno del mismo navegador.
**Errores comunes:** issuer/cliente/endpoints discordantes, tokenauth incorrecto, 401
identidad no verificada; no existe input para pegar ID token y certificar la prueba.

#### SAML: inputs propios

**Para que sirve:** entrada SAML con firma comprobada. **Acceso y requisitos:** SSO/
Integraciones, emergencia local y SSO aprobado; material SP/IdP de responsables reales.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Entity ID | Texto | Si | Identidad SAML. | 1 a 512, sin whitespace/NUL. | [Entity ID aprobado] |
| Certificado publico IdP PEM | Area de texto | Si | Verificar firma IdP. | 1 a 16384, X509 PEM publico; no clave privada. | [Certificado IdP aprobado] |
| Certificado publico SP PEM | Area de texto | Si | Certificado SP. | 1 a 16384, X509 PEM, debe corresponder a clave privada SP. | [Certificado SP aprobado] |
| Clave privada SP PEM | Secret multilinea | Si al crear; opcional al editar | Firma privada SP. | Hasta 65536 y limite material en bytes; RSA >=2048, sin password PEM, correspondiente al certificado SP. Vacio conserva anterior. Solo UI privada. | [Material privado introducido aqui, nunca en manual/chat] |

**Ejemplo guiado:** comunes/SSO/materiales, Guardar; Probar con emergencia y autenticacion
del IdP en navegador. **Errores comunes:** clave/certificado no coincidentes, formato/tipo/
longitud/firma invalidos; no pegar XML libre ni clave en CA publica PEM.

#### LDAP: inputs propios

**Para que sirve:** autenticar directorio por LDAPS/STARTTLS. **Acceso y requisitos:**
SSO/Integraciones, destino Directorio completo y DN/atributos autorizados.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Puerto TLS | Numero entero | Si | Puerto directorio. | 1 a 65535, coherente con ldaps/starttls. | `636` solo si LDAPS aprobado |
| Proteccion | Selector | Si | TLS del directorio. | ldaps/starttls; no LDAP plano. | LDAPS |
| Bind DN | Texto | Si | Identidad de consulta. | 1 a 1000, DN parseable. | [DN de bind aprobado] |
| Base de busqueda DN | Texto | Si | Alcance de busqueda. | 1 a 1000, DN parseable. | [Base DN aprobada] |
| Atributo de usuario | Selector | Si | Buscar login. | uid/sAMAccountName/userPrincipalName. | uid si corresponde |
| Identificador estable | Selector | Si | Identidad no mutable por renombre. | entryUUID/objectGUID. | entryUUID si existe |
| Credencial del bind | Password | Si al crear; opcional al editar | Secreto de consulta. | 1 a 16384; vacio conserva anterior al editar. | [Credencial introducida directamente] |

**Ejemplo guiado:** comunes/Directorio ocho inputs/puerto/proteccion/DNs/atributos/secreto,
Guardar; Probar exige usuario/password de directorio y passwords locales indicados abajo.
**Errores comunes:** DN/atributo incorrecto, usuario no encontrado/unico, TLS/DNS; no activar
JIT sin mapeos aprobados para resolver una identidad no vinculada.

#### GitHub / GitLab: inputs propios y repositorios aprobados

**Para que sirve:** referencias/recepcion Git permitidas, no editar repositorios.
**Acceso y requisitos:** DevOps/Integraciones, API/origen/repositorios y secretos aprobados.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Origen web HTTPS | Texto | Si | Base de enlaces web. | 9 a 512, origen HTTPS exacto sin ruta/query/fragmento; GitHub publico API api.github.com, empresarial API/web hosts coinciden segun schema. | [Origen web autorizado] |
| ID numerico del repositorio | Texto, solo alta | Si | Repositorio aprobado. | Numero positivo, <=128 caracteres, sin cero inicial. | [ID real aprobado] |
| Ruta exacta del repositorio | Texto, solo alta | Si | Ruta permitida. | 3 a 512, alfanumericos/guion/guion bajo/punto/barra, >=2 segmentos no vacios, sin . o ..; GitHub publico owner/repo exacto. | [Organizacion/repositorio autorizado] |
| Access token del proveedor | Password | Si al crear; opcional al editar | Credencial de API. | 1 a 16384; al editar reemplazar ambos secretos o conservar ambos. | [Access token introducido directamente] |
| Secreto HMAC del webhook GitHub | Password, GitHub | Si al crear; opcional al editar | Firma entrante. | 16 a 1024 en UI y bytes en material; reemplazar junto a access token. | [Secreto HMAC aprobado] |
| Token nativo del webhook GitLab | Password, GitLab | Si al crear; opcional al editar | Verificacion nativa. | 16 a 1024 en UI y bytes en material; reemplazar junto a access token. | [Token nativo aprobado] |

Repositorios aprobados tiene seleccion previa y formulario de cambio:

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Repositorio | Selector previo | Si | Nuevo/existente. | Nuevo deshabilitado a 100; indice interno, no UUID manual. | Nuevo repositorio |
| Accion | Selector, existente | Si | Cambiar/retirar aprobacion. | change/remove; no elimina repositorio remoto. | Cambiar |
| ID numerico del repositorio | Texto en segundo modal | Si incluso para remove | Identidad de lista. | Positivo <=128; listado final 1 a 100 IDs unicos. | [ID autorizado] |
| Ruta exacta | Texto en segundo modal | Si incluso para remove | Ruta aprobada. | <=512 y reglas anteriores; unica ignorando mayusculas. | [Ruta autorizada] |
| Contrasena local actual | Password en segundo modal | Si | Reautenticar cambio. | 1 a 128 exacta; no en seleccion previa. | [Contrasena actual] |
| Motivo | Area de texto en segundo modal | Si | Auditar revision. | 10 a 1000. | `Agregar el repositorio expresamente aprobado para la trazabilidad documental.` |

**Ejemplo guiado:** Guardar conector, Repositorios aprobados, nuevo/existente, segundo
modal, Guardar; Probar/Activar revision cambiada. Eventos Git recibidos es readonly paginado,
sin formulario para fabricar eventos. **Errores comunes:** duplicados/cero repositorios,
secretos incompletos, endpoint no permitido; retirar aprobacion no borra historia ni Git.

#### Webhook saliente: secreto de firma

**Para que sirve:** firmar entrega al receptor autorizado. **Acceso y requisitos:**
Webhooks salientes/Integraciones, destino Webhook completo y receptor preparado.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Secreto de firma opcional | Password | No al crear | Material de firma. | UI 32 a 1024; servicio valida bytes. Vacio en alta genera secreto seguro y lo muestra una vez; vacio en edicion conserva. | [Secreto aprobado o vacio para generacion] |

**Ejemplo guiado:** comunes/Webhook nueve inputs/secreto o vacio, Guardar; si generado,
modal readonly Secreto emitido una sola vez permite Copiar secreto/Cerrar para custodia
privada del receptor. Probar/Activar despues. **Errores comunes:** secreto corto/TLS/IP;
firma no demuestra entrega exitosa ni autoriza publicar datos completos a cualquier URL.

#### Conectores: Probar, Activar, Desactivar y lectura de pruebas

**Para que sirve:** acreditar revision antes de habilitar. **Acceso y requisitos:**
Administrador y tipo habilitado; audiencia/identidades autorizadas. OIDC/SAML requiere
recorrido del proveedor y retorno en el mismo navegador, no prueba de token pegado.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Confirmo este destino y audiencia para la prueba sintetica | Checkbox en Probar | Si, true | Consentimiento. | True; todos los endpoints guardados tambien aprobados. | Marcar con autorizacion |
| Confirmo la ventana de revocacion configurada | Checkbox en Probar SSO | Si para SSO, true | Acreditar limite federado. | Solo OIDC/SAML/LDAP; no en DevOps/webhook. | Marcar tras revisar ventana |
| Contrasena del administrador local de emergencia | Password en Probar SSO | Si para SSO | Comprobar alternativa local. | 1 a 128 exacta; cuenta seleccionada activa/admin/no bloqueada. | [Password introducida directamente por operador autorizado] |
| Usuario de prueba del directorio | Texto en Probar LDAP | Si para LDAP | Identidad de prueba autorizada. | 1 a 254; no se solicita en OIDC/SAML. | [Usuario de prueba aprobado] |
| Contrasena de prueba del directorio | Password en Probar LDAP | Si para LDAP | Autenticacion directorio. | 1 a 16384 exacta; nunca token pegado. | [Password de prueba introducida directamente] |
| Contrasena local actual | Password en Probar/Activar/Desactivar | Si | Reautenticar operador. | 1 a 128 exacta; distinta funcion de password de emergencia. | [Password local actual] |
| Motivo | Area de texto en Probar/Activar/Desactivar | Si | Auditar accion. | 10 a 1000. | `Verificar el proveedor y retorno de identidad con audiencia expresamente aprobada.` |

Activar/Desactivar solo solicitan los dos ultimos inputs; las confirmaciones SSO son de
Probar. **Ejemplo guiado:** Guardar, Probar/confirmaciones/passwords/motivo; OIDC/SAML
autentican en proveedor y esperan retorno; LDAP verifica identidad explicita. Revise
Aprobada/conector inactivo. Activar revision probada en <=10 minutos con password/motivo,
sin cambiar configuracion/emergencia/mapeos. Historial de pruebas es readonly paginado.
**Errores comunes:** 422 consentimiento/SSO_BROWSER_IDENTITY_REQUIRED, 401 credenciales,
409 prueba/contexto/version/emergencia no disponible. Abrir el IdP no acredita retorno.

#### Conectores SSO: Mapeos JIT

**Para que sirve:** altas limitadas de identidades verificadas, no vincular automaticamente
por email ni crear Admin/Gerente. **Acceso y requisitos:** Administrador, SSO/Integraciones,
atributos/departamentos aprobados; perfil existente exige vinculacion local, no se pisa.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mapeo | Selector previo | Si | Nuevo/existente/desactivar todos. | Hasta 20; opcion Retirar todos los mapeos y desactivar JIT. Primer modal solo selecciona. | Nuevo mapeo |
| Accion | Selector, existente | Si | change/remove. | Lista final coherente con JIT; retirar no borra personas creadas. | Cambiar |
| Atributo | Texto OIDC/SAML o selector LDAP | Si | Atributo a comparar. | Texto 1 a 120 alfanumerico/_.:/-; LDAP allowlist debajo. | [Atributo acordado] |
| Valor literal exacto | Texto preservando espacios | Si | Valor de comparacion. | 1 a 512 sin CR/LF/NUL; pareja atributo/valor unica. No recortar/cambiar caso arbitrariamente. | [Valor literal aprobado del IdP] |
| Rol permitido | Selector | Si | Rol autorizado de alta. | Solo lider/colaborador. | Colaborador |
| Departamento aprobado | Selector | Si | Alcance nuevo. | Activo, consistente con conector departamental. | Operaciones de Ejemplo |
| Atributo de correo verificado | Texto OIDC/SAML | Si | Correo comprobado. | 1 a 120; OIDC exactamente email. | email para OIDC |
| Atributo de correo | Selector LDAP | Si | Correo de directorio. | Allowlist LDAP. | mail si disponible |
| Atributo de nombre | Texto OIDC/SAML o selector LDAP | Si | Nombre verificado. | Texto 1 a 120 o allowlist; no inventar si falta. | name si IdP lo provee |
| JIT habilitado solo para los mapeos aprobados | Checkbox | Si con 1 a 20 mapeos | Permitir altas acotadas. | UI true con lista no vacia, false con vacia; matches ambiguos rechazados. | Solo con aprobacion de altas |
| Retirar todos los mapeos y desactivar JIT | Checkbox en retirada total | Si, true cuando elegido | Retirar autorizacion. | JIT=false/lista vacia/atributos null; no borra identidades ni personas. | Marcar para retirada aprobada |
| Contrasena local actual | Password en segundo modal | Si | Reautenticar cambio. | 1 a 128 exacta; no en seleccion previa. | [Contrasena actual] |
| Motivo | Area de texto en segundo modal | Si | Auditar revision. | 10 a 1000. | `Aprobar exclusivamente el alta de colaboradores del grupo departamental indicado.` |

Allowlist LDAP: memberOf, department, departmentNumber, employeeType, title, ou,
userPrincipalName, mail, displayName, givenName, sn. **Ejemplo guiado:** Mapeos JIT, Nuevo,
atributo/valor/Colaborador/departamento/correo/nombre/JIT/password/motivo, Guardar;
Probar/Activar otra vez. Retirada total: seleccion, confirmacion/password/motivo.
**Errores comunes:** >20/duplicados/lista y estado incoherentes, correo OIDC distinto de
email, mapeos ambiguos, perfil existente no vinculado; no ampliar roles para resolverlo.

#### Actores tecnicos y API Keys

**Para que sirve:** delegar con propietario humano, scope/rate/red/expiracion explicitos.
**Acceso y requisitos:** Administrador + API keys/Integraciones, boveda y personas/deptos
activos. Permiso efectivo es interseccion de clave, actor y humano, mas alcance del recurso.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre | Texto en Crear/Editar actor | Si | Identificar actor. | 1 a 120. | `Consulta tecnica documental` |
| Departamentos aprobados | Selector multiple en actor | Si | Delegacion de scope. | 1 a 100 unicos/activos. | Operaciones de Ejemplo |
| Acciones aprobadas | Selector multiple en actor | Si | Acciones permitidas. | 1 a 5 unicas: tasks:read/tasks:create/tasks:update_metadata/subtasks:create/notifications:dispatch. | Lectura de tareas |
| Activo | Checkbox en actor | Si/No | Delegacion vigente. | Guardar incrementa token_version e invalida claves de version anterior. | Solo para actor autorizado |
| Contrasena local actual | Password en actor | Si | Reautenticar. | 1 a 128 exacta. | [Contrasena actual] |
| Motivo | Area de texto en actor | Si | Auditar permisos. | 10 a 1000. | `Autorizar solo consultas tecnicas de tareas del departamento.` |

Emitir/Rotar API Key tiene estos inputs:

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nombre | Texto | Si | Identificar clave. | 1 a 120. | `Consulta documental de ejemplo` |
| Actor tecnico | Selector | Si | Delegacion vigente. | Activo; rotacion mismo actor. | Consulta tecnica documental |
| Propietario humano | Selector | Si | Persona responsable. | Activo; Admin/Lider tres scopes, Gerente/Colaborador solo tasks:read; rotacion mismo propietario. | Lider autorizado |
| Permisos | Selector multiple | Si | Acciones de clave. | 1 a 3 unicas tasks:read/tasks:create/tasks:update_metadata, subset de actor/humano; rotar conserva/reduce. | Lectura de tareas |
| Departamentos | Selector multiple | Si | Alcance de clave. | 1 a 100 activos/unicos, subset del actor; Lider/Colaborador exactamente propio; rotar conserva/reduce. | Operaciones de Ejemplo |
| Solicitudes por minuto | Numero entero | Si | Rate de clave. | Alta 1 a 1000; rotacion <= rate anterior. | `10` |
| Expiracion UTC | Fecha y hora | Si | Caducidad. | UI interpreta como UTC/minuto real; servidor entre 1 y 90 dias desde emision inclusive. Elegir nuevamente al rotar. | [Fecha UTC aprobada dentro de limite] |
| Acceso de red | Selector | Si | unrestricted/cidr. | Unrestricted no amplia permisos de negocio; rotar no pasa de CIDR a unrestricted. | Redes CIDR aprobadas |
| Redes CIDR aprobadas | Area de texto | Si con cidr | Redes origen. | UI <=5000; 1 a 100 canonicas/unicas, una por linea, sin bits de host; rotar solo subredes anteriores. | [CIDR exacta aprobada] |
| Contrasena local actual | Password | Si | Reautenticar emision/rotacion. | 1 a 128 exacta. | [Contrasena actual] |
| Motivo | Area de texto | Si | Auditar clave. | 10 a 1000. | `Emitir una clave de lectura limitada al departamento y redes aprobados.` |

**Ejemplo guiado:** actor limitado, Guardar; API Key, propietario/subset/rate/expiracion/
red/password/motivo, Guardar; modal readonly Secreto emitido una sola vez permite Copiar
secreto/Cerrar para custodia privada autorizada. GET no recupera secreto. Rotar revoca
anterior/emite otra atomicamente, sin ampliar delegacion.
**Errores comunes:** 422 scopes/delegacion/expiracion/CIDR/rotacion ampliada, 409 clave
revocada/caducada o version; 401 cambio de version humano/actor, 429 rate al usar.
Una clave de Gerente no crea ni modifica tareas.

#### Identidades y revocacion de claves

**Para que sirve:** observar vinculos y retirar delegaciones. **Acceso y requisitos:**
Administrador + SSO para Identidades/API keys para claves. Vinculo propio desde Perfil,
no alta manual de identidad externa en esta pestana.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Contrasena local actual | Password en Revocar API Key / Revocar identidad empresarial | Si | Reautenticar retirada. | 1 a 128 exacta; version/ID automaticos; solo registro no revocado ofrece boton. | [Contrasena actual] |
| Motivo | Area de texto en esos modales | Si | Auditar retirada. | 10 a 1000. | `Revocar el vinculo empresarial que ya no esta autorizado.` |

**Ejemplo guiado:** Identidades, revise persona/vinculo, Revocar/password/motivo, Guardar;
o API Keys, Revocar con mismos inputs. **Errores comunes:** version/registro no visible;
no borra usuario ni historia. Listado Identidades no ofrece Crear ni inputs subject/token.

#### Suscripciones: Crear / Editar o pausar

**Para que sirve:** elegir eventos/departamentos del webhook. **Acceso y requisitos:**
Administrador + Webhooks salientes/Integraciones; habilitar exige conector activo y
propietario en scope. Pausar conserva identidad/historia.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Conector saliente | Selector | Si | Destino del webhook. | Solo outgoing_webhook; inmutable al editar. | Webhook aprobado |
| Propietario humano | Selector | Si | Alcance humano del aviso. | Activo/en scope al habilitar; inmutable al editar. | Lider autorizado |
| Departamentos aprobados | Selector multiple | Si | Audiencia. | 1 a 100 unicos, compatibles con propietario/conector. | Operaciones de Ejemplo |
| Eventos aprobados | Selector multiple | Si | Tipos publicados. | 1 a 10 unicos: dependency_changed/impediment_changed/comment_changed/recurrence_generated/assignment/upcoming_due/overdue/due_date_request/due_date_decision/evaluation_finalized. | Cambio de impedimento |
| Intentos maximos | Numero entero | Si | Limite entrega. | 1 a 10. | `3` |
| Espera inicial (s) | Numero entero | Si | Reintento inicial. | 5 a 300. | `30` |
| Espera maxima (s) | Numero entero | Si | Techo espera. | 300 a 86400. | `3600` |
| Habilitada | Checkbox | Si/No | Emitir/pausar. | True exige destino activo/propietario en scope; no instala worker. | Solo con autorizacion |
| Contrasena local actual | Password | Si | Reautenticar. | 1 a 128 exacta. | [Contrasena actual] |
| Motivo | Area de texto | Si | Auditar suscripcion. | 10 a 1000. | `Publicar solo los cambios de impedimento autorizados de este departamento.` |

**Ejemplo guiado:** Suscripcion, conector/propietario/deptos/eventos/limites/habilitada/
password/motivo, Guardar; pausar mediante Editar/desmarcar Habilitada/motivo.
**Errores comunes:** 409 identidad inmutable/version, 422 scope/conector/eventos; se
revalida alcance vigente, no basta que propietario estuviera autorizado al crear.

#### Entregas: filtros, intentos y replay vinculado

**Para que sirve:** observar entrega y solicitar nueva vinculada sin reescribir resultado
original. **Acceso y requisitos:** Administrador + Webhooks salientes/Integraciones.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Estado | Selector en Filtrar entregas | Si | Estado consultado. | all/pending/sending/delivered/dead_letter/cancelled traducidos; all no filtra. | Cola agotada |
| Suscripcion | Selector en Filtrar | Si | Delimitar listado. | Todas o suscripcion existente autorizada. | Suscripcion de ejemplo |
| Desde UTC | Fecha/hora opcional en Filtrar | No | Inicio inclusivo de creacion. | UTC/minuto real; <=Hasta si ambos informados. | `2027-01-04T00:00` |
| Hasta UTC | Fecha/hora opcional en Filtrar | No | Fin inclusivo de creacion. | UTC valido >=Desde. | `2027-01-04T23:59` |
| Contrasena local actual | Password en Crear nueva entrega vinculada | Si | Reautenticar replay. | 1 a 128; solo terminal delivered/dead_letter/cancelled, suscripcion habilitada/scope/contexto vigentes. | [Contrasena actual] |
| Motivo | Area de texto en replay | Si | Auditar nuevo envio. | 10 a 1000; ID/idempotency automaticos. | `Solicitar un reenvio vinculado tras verificar receptor y permisos vigentes.` |

**Ejemplo guiado:** Filtrar/Aplicar sin password/motivo; Intentos abre readonly paginado
de resultado/HTTP/latencia/instante. Terminal autorizada, Crear replay vinculado/password/
motivo, Guardar crea pending nueva referenciada al original.
**Errores comunes:** UTC/409 no terminal o suscripcion pausada/collision/403 scope revocado.
No hay input para editar payload/destino/marcar entregada; replay guardado no demuestra
aceptacion por el receptor.

### 18. Operaciones avanzadas: /administracion/operaciones

**Para que sirve:** salud, respaldo/verificacion aislada, conservacion y delegacion del
agente. **Acceso y requisitos:** Administrador, Operaciones avanzadas, revision compatible;
agente/boveda/destino aprobados para operaciones, no para solo leer una politica.
Fuentes: [pagina](src/app/admin/advanced.page.ts), [schema](backend/app/schemas/bulk.py),
[reglas](backend/app/services/advanced_operations.py).

#### Salud

**Para que sirve:** observar BD/revision, boveda, configuracion de evidencia, agente y
ultimo respaldo. **Acceso y requisitos:** Administrador/flag, revision compatible. No
contiene inputs editables: Recargar consulta estado, no repara BD ni migra. **Ejemplo
guiado:** Salud, revise cada estado y reporte soporte si no disponible. **Errores comunes:**
503 revision/integridad; agente activo o respaldo registrado no acredita aceptacion
operativa cliente ni que el backup tenga restauracion verificada.

#### Agente: Registrar / Editar

**Para que sirve:** registrar delegacion al agente local, no instalar servicio ni ejecutar
comandos privilegiados desde runtime. **Acceso y requisitos:** Administrador/flag, actor
tecnico activo, destino UUID aprobado y autenticacion acordada con operador del agente.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Actor tecnico aprobado | Selector | Si | Delegacion de agente. | Actor existente activo; lista no crea uno ni exige un scope adicional inventado para este formulario. | Actor aprobado para operaciones |
| Capacidades aprobadas | Selector multiple | Si | Tipo de operaciones. | 1 a 2 unicas: backup/restore_verify; prueba debe devolver todas las capacidades seleccionadas. | Respaldo y Verificacion aislada |
| Referencia UUID del destino aprobado | Texto | Si | Referencia externa de destino. | UUID real acordada; no ruta, DSN ni UUID inventado en ejemplo. | [UUID del destino aprobado] |
| Secreto de autenticacion del agente | Password | Si, tambien al editar | Credencial write-only. | 32 a 256 ASCII imprimibles sin espacios (33 a 126); se reemplaza en cada registro/edicion. | [Secreto introducido directamente] |
| Contrasena local actual | Password | Si | Reautenticar. | 1 a 128 exacta. | [Contrasena actual] |
| Motivo | Area de texto | Si | Auditar revision. | 10 a 1000. | `Registrar las capacidades y destino expresamente aprobados del agente local.` |

**Ejemplo guiado:** Registrar/Editar agente, complete los seis inputs, Guardar deja
inactivo y sin prueba vigente; Probar, revisar, Activar <=10 minutos. **Errores comunes:**
422 actor inactivo/UUID/secreto/capacidades, 409 version, 503 boveda/agente; no autoriza
conectar a origen administrativo ni instalar por el solo registro de metadata.

#### Agente: Probar / Activar / Desactivar

**Para que sirve:** verificar identidad/capacidades y habilitar revision. **Acceso y
requisitos:** Administrador/flag, configuracion registrada y agente disponible; Activar
exige misma revision probada en <=10 minutos y vuelve a consultar capacidades.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Contrasena local actual | Password en los tres modales | Si | Reautenticar accion. | 1 a 128 exacta; version del agente automatica. | [Contrasena actual] |
| Motivo | Area de texto en los tres modales | Si | Auditar accion. | 10 a 1000. | `Probar las capacidades aprobadas del agente local antes de habilitarlo.` |

**Ejemplo guiado:** Probar agente/password/motivo, Guardar; revise resultado. Activar/
password/motivo dentro de plazo; Desactivar mismos inputs. **Errores comunes:** 503 no
registrado/no disponible/capacidad ausente, 409 OPERATIONS_AGENT_TEST_REQUIRED/version;
una prueba fallida desactiva, una prueba aprobada no instala ni habilita por si sola.

#### Respaldos: Solicitar respaldo / Solicitar restauracion aislada

**Para que sirve:** crear solicitud idempotente para agente supervisado. Restore verifica
backup en destino aislado; no reemplaza origen ni publica actualizacion. **Acceso y
requisitos:** Administrador/flag, agente activo/revision probada y capacidad backup o
restore_verify respectivamente; para verificar, registro de respaldo existente.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Contrasena local actual | Password en ambos modales | Si | Reautenticar solicitud. | 1 a 128 exacta; version del agente/backup y clave idempotente UUID automaticas. | [Contrasena actual] |
| Motivo | Area de texto en ambos modales | Si | Auditar solicitud. | 10 a 1000. | `Solicitar la verificacion aislada del respaldo aprobado sin sustituir el origen.` |

**Ejemplo guiado:** Respaldos, Solicitar respaldo/password/motivo, Guardar; revise
Solicitudes/Pendiente/Completada/Fallida/Pausada y recargue. Para backup concreto,
Solicitar restauracion aislada/password/motivo, Guardar y espere evidencia del agente.
No hay inputs de ruta/archivo/DSN/password PostgreSQL ni boton Restore origen en esta UI.
**Errores comunes:** 503 agente/capacidad, 404 respaldo, 409 version/idempotency distinta;
Operacion registrada no significa backup verificado/restauracion realizada. El runtime
no ejecuta comandos privilegiados, y toda administracion real requiere autorizacion propia.

#### Retencion: Crear / Editar politica de conservacion

**Para que sirve:** registrar minima conservacion/legal hold/responsable/aprobacion;
**no purgar** evidencia/historia/auditoria ni finales. **Acceso y requisitos:** Administrador,
Operaciones avanzadas, responsable activo/aprobacion real.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Categoria | Selector | Si | Objeto conservado. | evidence/audit/task_history/evaluations/releases/import_staging/reports/backups, traducidos; inmutable al editar. | Historia de tareas |
| Conservacion minima (dias) | Numero entero | Si | Minimo acordado. | 1 a 36500; no autoriza borrar al alcanzar plazo. | `365`, solo si plazo aprobado |
| Retencion legal | Checkbox | Si/No | Hold legal adicional. | Booleano; no reemplaza minima conservacion. | Marcar si existe obligacion |
| Responsable | Selector | Si | Persona responsable. | Usuario existente activo; UI puede listar inactivos pero servidor los rechaza. | [Responsable aprobado] |
| Referencia de aprobacion | Texto | Si | Decision formal de conservacion. | 10 a 200, no referencia inventada. | [Referencia real aprobada] |
| Contrasena local actual | Password | Si | Reautenticar. | 1 a 128 exacta. | [Contrasena actual] |
| Motivo | Area de texto | Si | Auditar politica. | 10 a 1000. | `Registrar la conservacion minima aprobada de la historia operativa.` |

**Ejemplo guiado:** Politica, categoria/plazo/hold/responsable/referencia/password/motivo,
Guardar; Editar mantiene categoria. **Errores comunes:** responsable inactivo, 409
RETENTION_CATEGORY_IMMUTABLE/version, plazo/referencia invalidos. El registro conserva
purge_authorized=false; no existe formulario/boton de purga ni permiso de truncar registros.

## Bloque 3: Planificacion, ejecucion y seguimiento

### 19. Planes: /planes y /planes/:id

**Para que sirve:** definir el marco inclusivo de objetivos y tareas; annual_plans es
nombre tecnico, no obliga un plan por anio ni un intervalo enero-diciembre. **Acceso y
requisitos:** Admin/Gerente crean/editan; Lider lee planes con objetivos de su departamento;
Colaborador no tiene gestion de planes. Politica y configuracion operativa completas.
Fuentes: [pagina](src/app/operations/planning.page.ts), [schema](backend/app/schemas/operations.py),
[reglas](backend/app/services/operations.py).

#### Crear plan / Editar plan

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Titulo | Texto | Si en alta/edicion | Identificar plan. | 1 a 200; editar no modifica periodo ni estado. | `Plan documental del primer trimestre` |
| Horizonte | Selector, solo alta | Si al crear | Clasificar intervalo. | Horizonte activo annual/semiannual/quarterly/monthly/custom; no calcula fechas ni fuerza duracion. | Trimestral |
| Inicio inclusivo | Fecha, solo alta | Si al crear | Primer dia. | ISO real <=Fin inclusivo. | `2027-01-01` |
| Fin inclusivo | Fecha, solo alta | Si al crear | Ultimo dia. | ISO real >=Inicio; intervalos pueden cruzar anios. | `2027-03-31` |
| [Etiqueta] · [Tipo] | Un input dinamico por campo aplicable, solo alta | Segun definicion | Valores iniciales. | Siete tipos y restricciones detallados en Valores de plantilla del apartado 15; campos activos de plan, requeridos al crear. Maximo 50 entradas por payload. | Valor real autorizado de cada definicion |
| Etiquetas | Selector multiple dinamico, solo alta si flag | No | Clasificar plan. | Hasta 100 activas/unicas/aplicables; no nombre libre. | Revision documental si definida |

**Ejemplo guiado:** Crear plan, titulo/horizonte/fechas/metadatos requeridos, Guardar crea
Borrador. No hay Descripcion, Estado, Motivo ni Contrasena en ese formulario. Editar plan
solo Titulo, Guardar; para campos/etiquetas use su editor separado, no reescriba datos
originales. **Errores comunes:** 409 configuracion incompleta/plan cerrado/version,
422 horizonte/fechas/campo requerido; Guardar no activa automaticamente.

#### Cambiar periodo / Activar / Cerrar plan

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Horizonte | Selector en Cambiar periodo | Si | Nueva clasificacion. | Codigo activo o mismo codigo anterior; conservar un horizonte archivado no permite elegir otro archivado. | Trimestral |
| Inicio inclusivo | Fecha en Cambiar periodo | Si | Nuevo inicio. | ISO <=Fin; debe seguir conteniendo objetivos y periodos de evaluaciones existentes. | `2027-01-01` |
| Fin inclusivo | Fecha en Cambiar periodo | Si | Nuevo fin. | ISO >=Inicio; no excluir objetivos/evaluaciones; no cascada de fechas. | `2027-04-30` si ampliacion aprobada |
| Motivo | Area de texto en Cambiar periodo | Si | Justificar cambio auditado. | 10 a 2000; version automatica. | `Ampliar el marco del plan sin modificar las fechas de sus objetivos.` |
| Motivo | Area de texto en Activar plan / Cerrar plan definitivamente | No; si informado 10 a 2000 | Justificar transicion de estado. | Solo draft->active y active->closed; no input editable de Estado ni password. | `Activar el plan una vez revisados todos los objetivos departamentales.` |

**Ejemplo guiado:** primero cree objetivo(s); Activar solicita motivo opcional, Guardar
exige al menos uno y departamentos activos. Cambiar periodo conserva hijos/cortes. Cerrar
plan definitivamente requiere cero tareas incompletas, guarda cierre del servidor y no
ofrece reapertura. **Errores comunes:** 409 DEPENDENCY_CONFLICT/INVALID_PLAN_TRANSITION/
version; no encoger padre esperando que mueva hijos. Avance es calculado, no un input.
Ver objetivos/Volver son enlaces; listado de planes no tiene filtro de anio inventado.

### 20. Objetivos: /objetivos y /objetivos/:id

**Para que sirve:** vincular resultado departamental al plan y contener tareas.
**Acceso y requisitos:** Admin/Gerente crean/editan; Lider consulta propios de su
departamento. Plan no cerrado, departamento/horizonte activos y configuracion completa.
Fuentes y reglas son las de Planes; comments/metadatos usan
[colaboracion](src/app/operations/collaboration.ts).

#### Listado, Departamento del objetivo y Crear / Editar

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Plan | Selector en filtro de listado | No | Consultar objetivos de un plan. | Todos o plan visible; solo lectura, sin motivo/password. | Plan documental del primer trimestre |
| Departamento | Selector en modal previo Departamento del objetivo | Si al crear | Resolver contexto de alta/metadatos. | Departamento activo autorizado; confirmacion previa no guarda objetivo ni pide motivo/password. | Operaciones de Ejemplo |
| Titulo | Texto en Crear/Editar | Si | Nombre de resultado. | 1 a 200. | `Expedientes documentales revisados` |
| Descripcion | Area de texto en Crear/Editar | No | Detalle del objetivo. | Maximo 10000; puede ser vacio, se envia explicitamente en edicion. | `Completar las revisiones acordadas y mantener trazabilidad de observaciones.` |
| Horizonte | Selector, solo alta | Si | Tipo de periodo. | Horizonte activo; no fuerza alineacion de meses. | Trimestral |
| Inicio inclusivo | Fecha, solo alta | Si | Inicio objetivo. | ISO real, dentro de plan y <=Fin. | `2027-01-04` |
| Fin inclusivo | Fecha, solo alta | Si | Fin objetivo. | ISO real >=inicio y <=fin de plan. | `2027-03-26` |
| Plan | Selector en Crear objetivo | Si | Padre definitivo. | Plan no cerrado; puede estar Borrador; no se cambia por Editar. | Plan documental del primer trimestre |
| [Etiqueta] · [Tipo] | Un input dinamico por definicion, solo alta | Segun definicion | Metadatos de objetivo. | Activos/aplicables al departamento; siete tipos del apartado 15 y requisitos al crear; hasta 50 entradas. | Cada valor autorizado |
| Etiquetas | Selector multiple dinamico, solo alta si flag | No | Clasificacion inicial. | Hasta 100 unicas/activas/aplicables. | Revision documental |

**Ejemplo guiado:** Crear objetivo, seleccione Departamento y confirme; llene formulario
principal con plan/periodo/titulo/descripcion/metadatos, Guardar. Editar cambia solo titulo/
descripcion; no parent/departamento/periodo. No hay Motivo/password en esos modales.
**Errores comunes:** 422 contencion/departamento/horizonte/campos, 409 plan cerrado/version;
crear no genera tareas automaticamente ni activa el plan padre.

#### Cambiar periodo y colaboracion del objetivo

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Horizonte | Selector en Cambiar periodo | Si | Nueva clasificacion. | Activo o codigo anterior conservado. | Trimestral |
| Inicio inclusivo | Fecha | Si | Inicio actualizado. | ISO real, dentro del plan; no excluir inicio de tareas. | `2027-01-04` |
| Fin inclusivo | Fecha | Si | Fin actualizado. | Dentro del plan; contiene tanto fin original como vigente de cada tarea. | `2027-03-31` si aprobado |
| Motivo | Area de texto | Si | Justificar cambio. | 10 a 2000; version automatica. | `Ampliar el objetivo sin alterar los compromisos originales de las tareas.` |

**Ejemplo guiado:** Cambiar periodo, revise padre/hijos, llene/motive y Guardar; sin cascada.
Campos y etiquetas abre editor dinamico; Comentarios comparte los controles detallados
en el apartado 21 y solo lectores autorizados. **Errores comunes:** 409 dependencia/version,
422 fuera de plan. No existe Activar/Cerrar objetivo en esta pagina: queda readonly por
plan cerrado. Avance es calculado. Ver plan/Ver tareas/Volver no son formularios.

Usar plantillas se realiza desde `/plantillas` con los dos pasos del apartado 15; no hay
boton de crear plantilla en estos formularios de Planes/Objetivos.

### 21. Tareas y detalle: /tareas y /tareas/:id

**Para que sirve:** ejecutar trabajo dentro del objetivo/plan, separando etapa, avance y
puntualidad original/vigente. **Acceso y requisitos:** Admin/Gerente alcance global, Lider
departamento, Colaborador solo asignadas/contexto minimo. Admin/Lider gestionan tareas;
Gerente no crea/edita/mueve tareas ni adjunta evidencia. Plan activo/configuracion completa
para escrituras; tarea completada es inmutable. Fuentes:
[listado](src/app/operations/tasks.page.ts), [detalle](src/app/operations/task-detail.page.ts),
[transiciones](src/app/operations/transition.ts), [schema](backend/app/schemas/operations.py),
[reglas](backend/app/services/operations.py).

#### Filtros del listado

**Para que sirve:** acotar tareas visibles sin ampliar permiso. **Acceso y requisitos:**
lector autorizado; Colaborador solo tiene los tres ultimos filtros, no agregados generales.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Plan | Selector | No | Padre consultado. | Todos o plan visible; no en Colaborador. | Plan documental |
| Departamento | Selector | No | Scope consultado. | Todos dentro del alcance o departamento autorizado; no en Colaborador. | Operaciones de Ejemplo |
| Objetivo | Selector | No | Padre de tareas. | Objetivo visible; no en Colaborador. | Expedientes documentales revisados |
| Responsable | Selector | No | Asignacion. | Usuario autorizado; no en Colaborador, que ya queda limitado a si mismo. | Luz Ejemplo |
| Etapa | Selector | No | Estado de flujo. | Etapa de catalogo; no cambia etapa al filtrar. | En curso |
| Prioridad | Selector | No | Prioridad consultada. | Catalogo disponible; no modifica prioridad. | Normal |
| Puntualidad vigente | Selector | No | Comparacion con fecha vigente. | pending/on_time/late/overdue traducidos; no filtra puntuacion personal ni cambia original. | Vencida |

**Ejemplo guiado:** seleccione uno o varios filtros, recarga automatica; Todos retira ese
filtro. Paginacion cambia pagina/tamano, no alcance. Busqueda/vistas separadas en apartado
25. **Errores comunes:** 404 referencias fuera de scope, 409 configuracion incompleta;
sin resultados no demuestra ausencia global de tareas.

#### Seleccionar objetivo / Crear tarea / Editar tarea

**Para que sirve:** crear tarea bajo objetivo autorizado o actualizar texto/prioridad
y exigencia de evidencia para completar.
**Acceso y requisitos:** Admin/Lider, plan activo/departamento activo/responsable valido.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Objetivo de un plan activo | Selector en modal previo | Si al crear | Fijar contexto padre. | Solo objetivos visibles de plan activo; Continuar no crea tarea. | Expedientes documentales revisados |
| Titulo | Texto en Crear/Editar | Si | Identificar trabajo. | 1 a 200. | `Revisar el expediente documental de ejemplo` |
| Descripcion | Area de texto en Crear/Editar | No | Detalle de trabajo. | Maximo 10000, vacio permitido. | `Verificar documentos y registrar observaciones en el recurso autorizado.` |
| Requiere evidencia para completar | Casilla en Crear/Editar | No; false por defecto | Reservar evidencia obligatoria para entregables formales. | Solo Admin/Lider en su alcance; no editar tareas completadas/anuladas. Al cerrar exige seleccionar evidencia verificada de esta tarea. No bloquea etapas intermedias salvo que la etapa exija evidencia. | Marcar para un expediente documental formal; dejar desmarcada para seguimiento ordinario. |
| Inicio | Fecha, solo Crear | Si | Inicio de tarea. | ISO real, dentro de objetivo y <=Compromiso. | `2027-01-04` |
| Compromiso | Fecha, solo Crear | Si | Fecha original y vigente inicial. | ISO real >=inicio y <=fin de objetivo; original se sella desde alta. | `2027-01-08` |
| Responsable | Selector, solo Crear | Si | Persona asignada. | Activo, no Gerente, mismo departamento del objetivo; no nombre libre. | Colaborador autorizado del departamento |
| Prioridad | Selector en Crear/Editar | Si en UI | Prioridad operativa. | Prioridad activa; API de alta admite null para resolver normal, pero UI exige seleccionar. Editar no admite null; puede mostrar actual archivada, pero servidor exige activa al enviarla. | Normal |
| [Etiqueta] · [Tipo] | Un input dinamico por definicion, solo Crear | Segun definicion | Valores iniciales. | Siete tipos del apartado 15, activos/aplicables y requisitos de creacion/etapa inicial; hasta 50 entradas. | Cada valor autorizado |
| Etiquetas | Selector multiple dinamico, solo Crear si flag | No | Clasificacion inicial. | Hasta 100 unicas/activas/aplicables. | Revision documental |

**Ejemplo guiado:** Crear tarea, objetivo/Continuar; complete formulario, Guardar abre
detalle. Etapa inicial viene del flujo, no del usuario; no hay input Estado/Avance/Cierre/
Motivo/password. Editar titulo/descripcion/prioridad y casilla de evidencia, Guardar/
version automatica. El Administrador puede desmarcar la exigencia global de Completado
en Etapas y marcar solo entregables formales; si la etapa requiere evidencia, esa
regla sigue aplicando aunque la tarea no la requiera. Detalle/Kanban muestran indicador.
El modal de cierre exige seleccion verificada y avisa si no hay archivos o las cargas
no estan habilitadas; un archivo ya verificado puede seleccionarse aunque no se puedan
hacer nuevas cargas. Omitir requires_evidence en una edicion API conserva el valor.
Contrato0016: [acta58](docs/03-estado-actual-y-roadmap.md#58-evidencia-obligatoria-por-tarea0016-2026-12-21).
**Errores comunes:** 422 fechas/prioridad/responsable/campo requerido, 409 plan no activo/
tarea completada/version; no cambiar parent o original a traves de Editar.

#### Reasignar / Cambiar inicio / Cambiar compromiso vigente

**Para que sirve:** cambios auditados que no alteran compromiso original. **Acceso y
requisitos:** Admin/Lider reasignan y cambian inicio; Admin/Gerente cambian compromiso.
Lider puede solicitar fecha, no decidirla. Plan activo/tarea abierta/version vigente.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Responsable | Selector en Reasignar tarea | Si | Nueva asignacion. | Usuario activo no Gerente, mismo departamento; no departamento nuevo. | Colaborador autorizado del departamento |
| Motivo | Area de texto en Reasignar | Si | Justificar asignacion. | 10 a 2000. | `Reasignar el expediente a la persona aprobada del mismo departamento.` |
| Nuevo inicio | Fecha en Cambiar inicio | Si | Reprogramar inicio vigente. | ISO real, dentro de objetivo, <=compromiso original y vigente; no excluir fechas de subtareas. | `2027-01-05` si compatible con hijos |
| Motivo | Area de texto en Cambiar inicio | Si | Justificar inicio. | 10 a 2000. | `Ajustar el inicio de la tarea sin modificar su compromiso original.` |
| Nuevo compromiso | Fecha en Cambiar compromiso vigente | Si | Nueva fecha vigente. | ISO real >=inicio y <=fin de objetivo; preservar original y cabida de subtareas. | `2027-01-11` si aprobado |
| Motivo | Area de texto en Cambiar compromiso | Si | Justificar decision directa. | 10 a 2000; permiso Admin/Gerente, no sustituye aprobacion de solicitud pendiente. | `Aprobar el compromiso vigente indicado conservando la fecha original.` |

**Ejemplo guiado:** abra accion autorizada, campo/motivo, Guardar y revise historia/
version. Solicitar fecha tiene Fecha propuesta/Motivo y flujo del apartado 22.
**Errores comunes:** 422 contencion/responsable, 409 DEPENDENCY_CONFLICT con hijos/version/
cierre; no hay cascada ni permiso de cambiar original, completed_at o puntualidad calculada.

#### Cambiar etapa: seleccion y confirmacion

**Para que sirve:** ejecutar una arista aprobada del workflow. **Acceso y requisitos:**
Admin/Lider/Colaborador en alcance; ademas rol permitido en arista activa y destino activo.
Gerente no mueve tareas. Plan activo/tarea abierta y campos requeridos del destino completos.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Etapa destino | Selector en Seleccionar etapa | Si cuando no se eligio por arrastre | Arista desde etapa actual. | Solo destinos ofrecidos por flujo; servidor valida arista/roles, no cualquier etapa activa. Continuar abre confirmacion. | En curso si transicion autorizada |
| Motivo | Area de texto en Cambiar a [etapa] | Solo si destino requires_reason | Explicar transicion. | 10 a 2000 cuando aparece; no se agrega si destino no lo exige. | `Iniciar la revision documental despues de validar la asignacion vigente.` |
| Evidencias adjuntas a la tarea | Selector multiple en confirmacion | Solo si destino requires_evidence | Seleccionar archivos ya adjuntos. | 1 a 100 IDs unicos, disponibles/verificados/de esta misma tarea; no input de carga en este modal. | Archivo verificado de la tarea |

**Ejemplo guiado:** Cambiar etapa, destino/Continuar; lea tarea/destino, motive/seleccione
archivos solo si requeridos, Guardar. Si no hay requisitos, confirmacion no tiene inputs.
Para destino completed, todas subtareas completas, predecesoras completas e impedimentos
resueltos; servidor fija cierre, sin reapertura. **Errores comunes:** 422 transicion/rol/
evidencia/motivo/campos, 409 PENDING_SUBTASKS/dependencias/impedimentos/version. Tener
100% de subtareas no cierra tarea por si mismo; no omitir requisito por storage no disponible.

#### Subtareas: crear, titulo, fechas y completar

**Para que sirve:** descomponer tarea y calcular avance. **Acceso y requisitos:** Subtareas
activo para escrituras; Admin/Lider en su alcance y Colaborador en su tarea asignada pueden
crear. Editar titulo o pasos corresponde a Admin/Lider; Gerente solo consulta el detalle.
Completar y cambiar compromisos conservan sus permisos anteriores. Heredan el responsable.

A partir del esquema0017, la descripcion de la **tarea** ocupa todo el ancho justo antes
de Subtareas. Cada **subtarea** tiene pasos propios: en Acciones seleccione el ojo
**Ver detalles**, tambien disponible tras el cierre. El dialogo muestra estado, puntualidad,
inicio, compromisos original/vigente, cierre real si aplica, version y pasos. Fechas y
referencias de soporte se pueden desplegar. Abrir o cerrar la consulta no escribe datos.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Titulo | Texto en Crear subtarea / Editar subtarea | Si | Nombre de parte del trabajo. | 1 a 200; no cambia responsable ni avance. | `Comprobar anexos documentales` |
| Detalle y pasos | Editor enriquecido en Crear/Editar | No | Documentar instrucciones y criterios. | Hasta 10000 caracteres incluido el formato; admite encabezados, listas, negrita, cursiva y enlaces HTTPS seguros. No interpreta HTML. | Lista numerada: revisar los anexos, contrastar las fechas y registrar la conclusion. |
| Inicio | Fecha en Crear subtarea | Si | Primer dia. | ISO dentro de tarea y <=Compromiso; no posterior al compromiso original de tarea. | `2027-01-04` |
| Compromiso | Fecha en Crear subtarea | Si | Original/vigente inicial de hijo. | ISO >=inicio, <=original de tarea y <=vigente de tarea. | `2027-01-06` |
| Nuevo inicio | Fecha en Cambiar inicio de subtarea | Si | Reprogramar inicio. | Dentro de tarea, <=original/vigente del hijo; no altera original. | `2027-01-05` si permitido |
| Motivo | Area de texto en Cambiar inicio | Si | Justificar cambio. | 10 a 2000; versiones padre/hijo automaticas. | `Ajustar el inicio de la comprobacion sin alterar su fecha original.` |
| Nuevo compromiso | Fecha en Cambiar compromiso de subtarea | Si | Fecha vigente del hijo. | >=inicio, <=vigente de tarea; conserva original hijo y contencion original padre. | `2027-01-07` si aprobado |
| Motivo | Area de texto en Cambiar compromiso | Si | Justificar decision. | 10 a 2000; Admin/Gerente. | `Aprobar la fecha vigente de la subtarea conservando su compromiso original.` |

**Ejemplo guiado:** Crear subtarea, indicar titulo/inicio/compromiso, anotar pasos y guardar.
El boton Editar del dialogo abre el mismo formulario de edicion cuando el rol y el estado
lo permiten. Un conflicto409 mantiene el borrador y bloquea reenvios hasta descarte y
recarga explicitos. Una descripcion vacia es valida; las subtareas anteriores a0017
muestran "Sin detalle registrado." hasta que alguien autorizado documente sus pasos.
Acciones de subtarea permite titulo/pasos/inicio/compromiso/solicitud segun rol. Completar
definitivamente abre confirmacion **sin inputs**; Guardar sella status/completed_at del
servidor y no admite reapertura. Solicitar fecha usa apartado 22.
**Errores comunes:** 409 tarea/subtarea completada/version de padre o hijo, 422 contencion/
flag; no editar avance manualmente. Cada subtarea completa aporta proporcion al avance,
pero tarea queda Pendiente de cierre hasta transicion final autorizada.

#### Evidencias: elegir, adjuntar y descargar

**Para que sirve:** conservar archivo privado verificado de esta tarea. **Acceso y
requisitos:** lectores de la tarea descargan; Admin/Lider/Colaborador autorizados adjuntan
solo con plan activo/tarea abierta/configuracion de almacenamiento y validador activo
verificada. Gerente no adjunta. Fuentes: [UI](src/app/operations/evidence.ts),
[reglas](backend/app/services/evidence.py), [contenido](backend/app/core/evidence.py),
[validador](backend/app/core/file_validation.py).

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Archivo (PDF, PNG o JPEG; maximo [limite] bytes) | File picker de un archivo | Si para Adjuntar | Evidencia privada. | No vacio, <=limite BD y techo 10485760 bytes; PDF/.pdf, PNG/.png, JPEG/.jpg/.jpeg con MIME coincidente y firma/terminacion correctas. Nombre 1 a 255, sin controles/barra/backslash/dos puntos. No ZIP/XLSX/DOC. | `revision-documental.pdf`, sintetico autorizado |

**Ejemplo guiado:** elija archivo del recurso autorizado, Adjuntar; no hay Motivo/password/
URL/UUID del archivo en UI. Servidor escanea/publica privado y registra hash/historia/
version; revise nombre/autor/tamano/modo y descargue con boton Descarga si autorizado.
Descartar archivo y recargar tarea es obligatorio despues de 409, no retry ciego.
**Errores comunes:** 413 vacio/exceso, 415 MIME/extension/firma, 422 nombre/malware,
503 storage/scanner, 409 version/cierre. StructuralOnly no certifica ausencia de malware;
en ese modo imagen debe pasar verificacion PNG/JPEG y <=16777216 pixeles. No aplicar
limites de branding a evidencia ni renombrar extension para eludir validacion. No DELETE.

#### Dependencias: Agregar predecesora / Retirar dependencia

**Para que sirve:** exigir finish-to-finish: predecesoras completas antes de cerrar la
sucesora. **Acceso y requisitos:** Dependencias activo, Admin/Lider, ambas tareas abiertas
visibles del mismo plan y departamento; no fuerza inicio, etapa, avance o fechas.
Fuentes: [UI colaboracion](src/app/operations/collaboration.ts),
[reglas colaboracion](backend/app/services/collaboration.py).

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Predecesora | Selector en Agregar | Si | Tarea requisito de cierre. | Candidatas del plan no completadas/no misma tarea; servidor exige mismo departamento/plan, ambas abiertas y grafo sin ciclos. | Tarea autorizada de comprobacion previa |
| Motivo | Area de texto en Agregar/Retirar | Si | Justificar vinculo/retirada. | 10 a 2000; versiones de sucesora/predecesora/plan automaticas. Retirar no tiene otros inputs. | `Exigir la comprobacion previa antes del cierre de la revision documental.` |

**Ejemplo guiado:** Predecesora, seleccione/motive, Guardar; revise Predecesora/Sucesora.
Retirar dependencia solicita solo motivo y archiva activa=false, no borra. **Errores
comunes:** 422 scope/ciclo/autovinculo, 409 duplicada/version/tarea completada; cierre
sucesora rechaza PENDING_PREDECESSORS. No retirar una dependencia para fingir cumplimiento.

#### Impedimentos: abrir y resolver

**Para que sirve:** registrar bloqueo real y resolucion auditada. **Acceso y requisitos:**
Impedimentos activo, Admin/Lider/Colaborador en tarea visible/abierta; Gerente no escribe.
Colaborador solo puede asignarse el impedimento a si mismo y resolver el propio.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Responsable del impedimento | Selector en Abrir | Si | Responsable de solucion. | Activo/no Gerente/mismo depto; si es Colaborador debe ser asignado a tarea; Colaborador actor solo si mismo. | Responsable autorizado del departamento |
| Severidad | Selector en Abrir | Si | Criticidad. | low/medium/high/critical traducidos; no score de persona. | Media |
| Tipo | Selector en Abrir | Si | Clase de bloqueo. | internal/external/resource/decision traducidos. | Decision |
| Area requerida | Texto en Abrir | No | Area de colaboracion necesaria. | Maximo 120; vacio se envia null. | `Revision documental` |
| Motivo | Area de texto en Abrir | Si | Explicar impedimento. | 10 a 2000; es la descripcion del bloqueo, no campo de comentario adicional. | `Falta una decision autorizada sobre el documento que debe revisarse.` |
| Resolucion | Area de texto en Resolver | Si | Evidenciar solucion. | 10 a 2000; impedimento abierto/propio o gestion Admin/Lider. | `La persona autorizada comunico la decision y se registro en el expediente.` |
| Motivo | Area de texto en Resolver | Si | Justificar cierre del impedimento. | 10 a 2000; versiones tarea/impedimento automaticas. | `Resolver el impedimento tras recibir y documentar la decision requerida.` |

**Ejemplo guiado:** Abrir, complete/motive, Guardar; no mueve etapa automaticamente.
Resolver, resolucion/motivo, Guardar fija closed_at. **Errores comunes:** 403 responsable/
propiedad, 422 propietario invalido, 409 ya resuelto/version; OPEN_IMPEDIMENTS impide
cierre final de tarea, aunque su etapa o porcentaje parezcan completos.

#### Campos y etiquetas: Editar valores

**Para que sirve:** actualizar metadatos aplicables sin alterar definiciones/historia.
**Acceso y requisitos:** flags correspondientes, Admin/Lider para tarea; Admin/Gerente
para plan/objetivo; recurso abierto. Lider/Colaborador no editan plan ni objetivo por
tener acceso de lectura. Cada fila tipo representa un input por definicion activa.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Etiqueta] · Texto | Texto dinamico | Segun etapa aplicable | Valor text. | Min/max definidos, <=2000, sin NUL; vacio elimina valor opcional, no requisito. | `EXP-001` si campo folio |
| [Etiqueta] · Numero | Decimal dinamico | Segun etapa aplicable | Valor number. | Finito, magnitud <100000000000000, <=4 decimales, min/max configurados. | `12.5` |
| [Etiqueta] · Fecha | Fecha dinamica | Segun etapa aplicable | Valor date. | ISO civil real. | `2027-01-04` |
| [Etiqueta] · Si o no | Checkbox dinamico | Segun etapa aplicable | Valor boolean. | False cuenta como valor; no texto si/no. | Marcar si corresponde |
| [Etiqueta] · Opcion | Selector dinamico | Segun etapa aplicable | Un valor catalogado. | Opcion activa de la misma definicion. | Recibido |
| [Etiqueta] · Varias opciones | Selector multiple dinamico | Segun etapa aplicable | Valores catalogados. | 1 a 50 activos/unicos si informado; vacio quita valor opcional. | Recibido/Revisado si definidos |
| [Etiqueta] · Direccion web | Texto dinamico | Segun etapa aplicable | Valor url. | <=2048, HTTPS/host, sin credenciales/whitespace/controles/backslash; puerto valido. | `https://documentos.ejemplo.local/expediente/EXP-001` |
| Etiquetas | Selector multiple | No | Tags actuales. | Hasta 100 activas/aplicables/unicas; quitar archiva relacion, no borra catalogo. | Revision documental |
| Motivo | Area de texto | Si | Auditar cambio de valores. | 10 a 2000; version del recurso automatica; hasta 50 campos por payload. | `Completar los valores aplicables a la revision documental autorizada.` |

**Ejemplo guiado:** Editar valores, complete campos requeridos/etiquetas/motivo, Guardar;
UI envia cambios de valores, no nuevos codigos ni JSON arbitrario. **Errores comunes:**
422 tipo/opcion/tag/requerido, 404 definicion no activa/no aplicable, 409 version/cierre.
Anadir una definicion obligatoria no inventa valores en recursos existentes; se completan
explicitamente antes de pasar a la etapa que los exige.

#### Comentarios, menciones, respuestas y anulacion

**Para que sirve:** conversacion versionada en tarea/objetivo, no chat externo. **Acceso y
requisitos:** Comentarios activo y lector de recurso no cerrado; Colaborador solo tarea
asignada, no objetivos generales. Editar/anular solo autor o Admin; respuestas mismo
recurso y profundidad maxima 5. Sin permisos por conocer un UUID.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mencionar usuario | Texto de busqueda fuera del modal | No | Buscar lectores para mencionar. | UI maximo 120; texto no vacio para buscar; retorna lectores activos autorizados, no cualquiera por email. | Parte de nombre autorizado |
| Comentario | Area de texto en Nuevo/Editar/Responder | Si | Contenido plano. | 1 a 10000, sin controles no admitidos; no HTML ejecutable; cuerpo final con menciones tambien <=10000. | `La revision del expediente esta lista para la comprobacion acordada.` |
| Menciones | Selector multiple en Nuevo/Editar/Responder | No | Personas notificables. | Hasta 50 IDs de lectores activos del recurso; UI agrega @nombre al cuerpo si no existe; servidor exige texto correspondiente. | Luz Ejemplo si es lectora autorizada |
| Motivo | Area de texto en Nuevo/Editar/Responder/Anular | Si | Auditar revision. | 10 a 2000; Anular solo muestra este input. Versiones comentario/recurso y parent automaticos. | `Registrar el avance documental y comunicarlo a los lectores autorizados.` |

**Ejemplo guiado:** busque lectores si desea mencionar; Comentar, texto/menciones/motivo,
Guardar. Responder fija padre del mismo recurso; Editar crea nueva revision, no sobrescribe
original; Anular solicita motivo, guarda revision de anulacion y muestra Comentario anulado.
Revisiones/Mas revisiones es lectura, no formulario de restaurar texto.
**Errores comunes:** 422 profundidad/mencion no visible/activa/texto faltante, 403 no autor/
Admin, 409 parent inmutable/anulado/version/recurso cerrado. No revele texto anulado en
lista/nombre de padre; no eliminar revision para corregir una errata.

#### Trazabilidad Git: Enlace verificado / Desactivar

**Para que sirve:** registrar referencia comprobada por API del proveedor. **Acceso y
requisitos:** Integraciones + DevOps, conector activo/scope y repositorio aprobado;
Admin/Lider/Colaborador escriben en tarea autorizada abierta, Gerente solo lectura.
Fuentes: [UI](src/app/operations/external-links.ts), [reglas](backend/app/services/devops.py),
[schema](backend/app/schemas/integrations.py).

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Repositorio | Selector en modal previo | Si | Destino aprobado. | Conector/repositorio autorizado por scope; no URL libre, primer modal no guarda. | Repositorio aprobado de ejemplo |
| Referencia | Selector en Enlace verificado | Si | Tipo Git. | issue, pull_request GitHub o merge_request GitLab, commit, branch. | issue |
| ID, hash completo o rama exacta | Texto que preserva espacios | Si | Identidad externa exacta. | <=128; issue/PR/MR entero positivo; commit hex minusculo de 40 o 64; branch primera letra/digito/guion bajo, resto letras/digitos/_./-, sin .., segmentos vacios, punto inicial/final o .lock. No espacios/arbitrary URL. | [ID real de issue aprobado] |
| Motivo | Area de texto en Enlace verificado / Desactivar enlace externo | Si | Auditar relacion. | 10 a 2000; Desactivar solo pide motivo, conserva registro. | `Vincular la referencia Git verificada que acredita el trabajo documental.` |

**Ejemplo guiado:** Enlace verificado/repositorio, referencia/ID/motivo, Guardar consulta
proveedor y revalida version/scope; Abrir referencia verificada usa URL canonica comprobada.
Desactivar conserva proyeccion/historia. **Errores comunes:** 404 conector/recurso no
disponible, 422 referencia, 409 duplicada/conector cambiado/version; no certifica que el
issue este resuelto ni cierra tarea automaticamente.

#### Historial y datos para soporte

**Para que sirve:** leer hechos auditados con actor, motivo e instante; Antes y despues
despliega campos legibles, Datos para soporte referencias tecnicas. **Acceso y requisitos:**
lector autorizado de tarea. No inputs editables, no filtros de actor/fecha inventados,
no boton de borrar/revertir. **Ejemplo guiado:** Consultar historial, Antes y despues,
Datos para soporte solo si necesario, Mas eventos. **Errores comunes:** nombre no
disponible no autoriza inventar identidad; referencias conservan UUID/codigo en soporte.
No alterar evento/original/cierre ni confundir historia de tarea con auditoria administrativa.

### 22. Solicitudes de fecha: /solicitudes-fecha y /solicitudes-fecha/:id

**Para que sirve:** proponer cambio y dejar decision formal distinta de fecha original.
**Acceso y requisitos:** Solicitudes de fecha activo; Admin/Gerente/Lider crean/consultan
en alcance. Colaborador no solicita en esta UI. Solo Admin/Gerente aprueban/rechazan;
aprobar exige operador distinto del solicitante, incluso si es Admin. Lider cancela solo
propias; Admin/Gerente cancelan en alcance. Fuentes:
[pagina](src/app/operations/requests.page.ts), [modal de alta](src/app/operations/task-detail.page.ts),
[reglas](backend/app/services/operations.py), [schema](backend/app/schemas/operations.py).

#### Solicitar cambio de fecha en tarea o subtarea

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Fecha propuesta | Fecha | Si | Nuevo compromiso vigente propuesto. | ISO real, distinta de vigente; >=inicio/dentro de padre y compatible con hijos; tarea/plan abiertos. Version tarea/subtarea al solicitar automatica. | `2027-01-11` si aprobado para proponer |
| Motivo | Area de texto | Si | Justificar solicitud. | 10 a 2000; no password ni input de aprobador. | `Solicitar ampliacion tras documentar la demora del insumo requerido.` |

**Ejemplo guiado:** detalle de tarea o menu subtarea, Solicitar fecha, propuesta/motivo,
Guardar; estado Pendiente no cambia compromiso. Otro Admin/Gerente revisa y decide.
**Errores comunes:** 422 UNCHANGED_DATE/contencion, 409 version/subtarea completada/hijos;
no publicar aprobacion informal como si ya estuviera registrada.

#### Listado y Aprobar / Rechazar / Cancelar

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Estado | Selector en listado | No | Filtrar solicitudes visibles. | Todos/pending/approved/rejected/cancelled traducidos; filtro readonly. | Pendientes |
| Motivo | Area de texto en Aprobar cambio de fecha | Si | Fundamentar aprobacion. | 10 a 2000; version solicitud y versiones de recurso capturadas al solicitar deben seguir vigentes; decisor distinto. | `Aprobar la fecha solicitada tras verificar contexto y versiones vigentes.` |
| Motivo | Area de texto en Rechazar solicitud | Si | Fundamentar rechazo. | 10 a 2000; solo Admin/Gerente; puede cerrar solicitud obsoleta sin modificar fecha. | `Rechazar esta propuesta porque el compromiso vigente debe conservarse.` |
| Motivo | Area de texto en Cancelar solicitud | Si | Retirar pendiente. | 10 a 2000; Lider solo propia, Admin/Gerente en alcance; no cambia compromiso. | `Cancelar la solicitud obsoleta para preparar una propuesta actualizada.` |

**Ejemplo guiado:** Pendientes/Revisar tarea o subtarea; lea anterior/propuesta/motivo/
versiones/recurso. Si aprobable, otro Admin/Gerente pulsa Aprobar/motivo/Guardar; fecha
vigente e historia/decision se guardan atomicas, original intacto. Rechazar/Cancelar
guardan terminal sin cambio de fecha. **Errores comunes:** 403 SELF_APPROVAL_FORBIDDEN,
409 REQUEST_TERMINAL/version/recurso completado; si recurso cambio, rechace/cancele y
presente nueva solicitud, no reescriba la anterior. Detalle no ofrece editar propuesta ni
solicitante; este puede mostrarse como UUID, no se inventa un nombre.

### 23. Kanban: /kanban

**Para que sirve:** ver tareas por etapa activa con recuento en alcance. **Acceso y
requisitos:** Kanban activo/configuracion operativa; Admin/Gerente global, Lider
departamento, Colaborador asignadas. Mover solo Admin/Lider/Colaborador mas rol permitido
en arista; Gerente lectura. Fuentes: [pagina](src/app/operations/execution.page.ts),
[consulta](backend/app/routers/execution.py), [transicion](src/app/operations/transition.ts).

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Plan | Selector | No | Acotar padre. | Todos o visible; no en Colaborador. | Plan documental |
| Departamento | Selector | No | Acotar scope. | Autorizado; no en Colaborador. | Operaciones de Ejemplo |
| Objetivo | Selector | No | Acotar tareas. | Visible; no en Colaborador. | Expedientes documentales revisados |
| Responsable | Selector | No | Acotar asignacion. | Usuario autorizado; no en Colaborador. | Colaborador del departamento |
| Etapa | Selector | No | Consultar columna. | Etapa de catalogo, no mutacion. | En curso |
| Prioridad | Selector | No | Acotar prioridad. | Catalogo autorizado. | Normal |
| Puntualidad vigente | Selector | No | Acotar puntualidad actual. | pending/on_time/late/overdue traducidos. | Vencida |

**Ejemplo guiado:** filtre, revise columnas/recuentos/Original/Vigente/Avance; Mas tareas
recupera otra pagina de columna (UI solicita 25 por columna). Para mover, arrastre a
destino o Cambiar etapa; modal del apartado 21 pide motivo/evidencias segun destino y
confirmacion. Arrastre no guarda sin esa confirmacion. Busqueda/vistas del apartado 25.
**Errores comunes:** 422 arista/rol/requisito, 409 version/cierre/subtareas/dependencias;
no se puede ordenar tarjetas para cambiar prioridad ni completar por porcentaje.

### 24. Timeline: /timeline

**Para que sirve:** comparar periodos sin editar compromisos desde grafica. **Acceso y
requisitos:** Timeline activo/configuracion/alcance; Admin/Gerente/Lider niveles permitidos,
Colaborador solo tarea/subtarea asignada. Fuentes: pagina/consulta anteriores.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Plan | Selector | No | Acotar plan. | Visible; no en Colaborador. | Plan documental |
| Departamento | Selector | No | Acotar scope. | Autorizado; no en Colaborador. | Operaciones de Ejemplo |
| Objetivo | Selector | No | Acotar padre. | Visible; no en Colaborador. | Expedientes documentales revisados |
| Responsable | Selector | No | Acotar tareas relacionadas. | Usuario autorizado; en niveles plan/objetivo filtra los que contienen tareas coincidentes; no en Colaborador. | Colaborador del departamento |
| Etapa | Selector | No | Acotar tareas relacionadas. | En plan/objetivo aplica existencia de tarea coincidente, no etapa del plan. | En curso |
| Prioridad | Selector | No | Acotar tareas relacionadas. | En plan/objetivo consulta tareas con esa prioridad, no prioridad del objetivo. | Normal |
| Puntualidad vigente | Selector | No | Acotar tareas relacionadas. | pending/on_time/late/overdue; no es punctuality propia de un plan. | Vencida |
| Nivel | Selector | Si | Tipo de elemento. | Planes/Objetivos/Tareas/Subtareas; Colaborador solo Tareas/Subtareas. | Tareas |
| Agrupar | Selector | No | Presentacion visual. | Elemento/Departamento/Responsable; no amplia scope; ausencia de metadata se muestra Sin agrupacion. | Responsable |

**Ejemplo guiado:** seleccione Nivel/filtros/Agrupar; Acercar/Alejar/Ajustar periodo son
botones de zoom, no campos ni cambios de fecha. Barra representa periodo vigente
inclusivo, Rombo compromiso original y Punto cierre real en zona oficial; tabla equivalente
permite leer fechas. Paginacion cambia elementos cargados, Ajustar solo esos elementos.
Busqueda/vistas reutiliza apartado 25. **Errores comunes:** filtros de tarea pueden dejar
plan/objetivo sin resultados; no arrastrar barras para reprogramar: grafica editable=false.
No inventar cierre original para planes/objetivos donde aparece No aplica.

### 25. Busqueda y vistas guardadas

**Para que sirve:** buscar recursos autorizados y reutilizar filtros. **Acceso y
requisitos:** Busqueda activo; Vistas guardadas para guardar/usar; tags/campos/impedimentos
solo con flags propios. Componente en Tareas/Kanban/Timeline, no pagina de busqueda
separada. Colaborador solo tareas/comentarios de alcance, sin planes/objetivos generales.
Fuentes: [UI](src/app/operations/search.ts), [schema](backend/app/schemas/collaboration.py),
[reglas](backend/app/services/collaboration.py).

#### Consulta y Filtros de busqueda

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Buscar | Texto | No | Palabras de consulta. | <=200; consulta servidor/fulltext espanol, no SQL ni busqueda de UUID privado. Vacio consulta por filtros. | `revision expediente` |
| Recurso | Selector | Si | Tipo buscado. | Tareas/Comentarios/Planes/Objetivos segun rol; Colaborador solo primeras dos. | Tareas |
| Etiquetas | Selector multiple en Filtros | No | Exigir tags activos relacionados. | Hasta 20 por consulta, todas deben coincidir; aparece si catalogo disponible, no en Colaborador. | Revision documental |
| Impedimentos abiertos | Selector en Filtros | No | Bloqueo actual. | Solo Tareas/flag Impedimentos; vacio no filtra, Con/Sin impedimentos verdadero/falso. | Con impedimentos |
| Campo | Selector en Filtros | No | Definicion para siguiente modal. | Definiciones activas del tipo/scope, no en Colaborador; UI elige un campo y luego un valor. | Folio documental |
| [Etiqueta] · Texto | Texto en modal del campo | Si si se selecciono Campo | Valor de comparacion text. | Min/max definidos <=2000, sin NUL. | `EXP-001` |
| [Etiqueta] · Numero | Decimal en modal del campo | Si si se selecciono Campo | Valor number. | Finito/magnitud <100000000000000/<=4 decimales/min-max. | `12.5` |
| [Etiqueta] · Fecha | Fecha en modal del campo | Si si se selecciono Campo | Valor date. | Fecha civil ISO real. | `2027-01-04` |
| [Etiqueta] · Si o no | Checkbox en modal del campo | Si si se selecciono Campo | Valor boolean. | Literal verdadero/falso; falso tambien valor consultable. | Sin marcar |
| [Etiqueta] · Opcion | Selector en modal del campo | Si si se selecciono Campo | Valor select. | Opcion activa de la definicion. | Recibido |
| [Etiqueta] · Varias opciones | Selector multiple en modal del campo | Si si se selecciono Campo | Valor multi_select. | 1 a 50 activas/unicas; contains exige incluir conjunto solicitado. | Recibido/Revisado |
| [Etiqueta] · Direccion web | Texto en modal del campo | Si si se selecciono Campo | Valor URL. | HTTPS/host/<=2048/sin credenciales ni whitespace. | `https://documentos.ejemplo.local/EXP-001` |
| Operador | Selector en modal del campo | Si | Comparacion. | eq todos; gte/lte solo Numero/Fecha; contains solo Texto/Varias opciones; texto contains sin diferencia de mayusculas. | eq (igual) |

**Ejemplo guiado:** Buscar/Recurso, Filtros opcionales, Guardar del modal solo configura
consulta; si selecciono Campo, valor/Operador/Guardar segundo modal. Ejecutar busqueda
consulta, no crea datos; resultados/recuento autorizados/paginacion. Aplicar filtro a la
vista solo con Recurso=Tareas: filtra listado/Kanban/Timeline ademas de sus filtros propios.
**Errores comunes:** 422 operador/tipo/cursor, 404 campo fuera de scope, ausencia de
resultados por tags/field inactivo; cambiar filtro exige nueva primera pagina, no reutilizar
cursor. No exponer recuento global a Colaborador ni inventar un builder de veinte campos:
API admite hasta 20 field filters, UI esta pasada construye uno.

#### Vistas guardadas: elegir, guardar, editar y archivar

**Acceso y requisitos:** personal todos; departamento solo Admin/Lider (Lider propio);
organizacion solo Admin/Gerente. Modificar existente solo propietario o Admin. Compartir
filtro no comparte permisos/datos ni elimina alcance de lector.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Vistas guardadas | Selector readonly de consulta | No | Cargar filtros y ejecutar consulta. | Vistas activas visibles del scope/propiedad; nombre + alcance. | Pendientes documentales |
| Nombre | Texto en Guardar/Editar | Si | Identificar vista. | 1 a 120; no ruta ni credencial. | `Pendientes documentales` |
| Alcance | Selector en Guardar/Editar | Si | Personal/departamento/organizacion. | Opciones segun rol; scope inmutable al editar aunque selector visible. | personal |
| Departamento | Selector Admin en Guardar/Editar | Si si alcance departamento | Contexto compartido. | Departamento activo; Lider usa propio automaticamente; null en otros scopes; inmutable existente. | Operaciones de Ejemplo |
| Actualizar filtros de esta vista | Checkbox solo Editar | No | Sustituir filtros almacenados por actuales. | Sin marcar conserva anteriores; tipo de recurso existente no cambia. | Marcar tras verificar nuevos filtros |
| Motivo | Area de texto Guardar/Editar/Archivar | Si | Auditar revision/archivo. | 10 a 2000; Archivar solo pide motivo; version automatico. | `Guardar los filtros autorizados para seguimiento documental del equipo.` |

**Ejemplo guiado:** prepare consulta, Guardar vista, nombre/alcance/depto si aplica/motivo,
Guardar; elegirla ejecuta busqueda. Editar modifica nombre/filtros si marcado; Archivar
desactiva con motivo sin borrar. **Errores comunes:** 403 scope/propiedad, 422 departamento,
409 SAVED_VIEW_IMMUTABLE_SCOPE/version; cree otra vista si necesita distinto tipo/scope.

## Bloque 4: Medicion, reportes e importacion

### 26. Analitica: /analitica

**Para que sirve:** comparacion departamental/tendencia mensual de cohortes, no ranking
automatico ni calificacion individual. **Acceso y requisitos:** Analitica activo, Admin/
Gerente global o Lider departamento; Colaborador sin metricas agregadas. Exportar requiere
Exports activo y exports:read. Fuentes: [UI](src/app/operations/analytics.page.ts),
[schema](backend/app/schemas/analytics.py), [cohorte](backend/app/services/analytics.py).

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Plan | Selector | No | Cohorte de plan. | Todos o plan visible; no limita a un anio unico. | Plan documental |
| Departamento | Selector | No | Cohorte departamental. | Alcance autorizado; Lider no consulta otro departamento. | Operaciones de Ejemplo |
| Responsable | Selector | No | Cohorte de tareas asignadas. | Usuario catalogado dentro de alcance; no convierte reporte en ranking. | Colaborador de Ejemplo |
| Compromiso original desde | Fecha | Si si se informa hasta | Inicio inclusivo de cohorte. | ISO real; ambas fechas o ninguna, inicio<=fin; filtra original_due_date. | `2027-01-01` |
| Compromiso original hasta | Fecha | Si si se informa desde | Fin inclusivo de cohorte. | Fecha original, no vigente ni created_at; puede incluir tareas reprogramadas fuera de fecha actual. | `2027-01-31` |
| Clase de etapa | Selector | No | Kind de etapa. | Todas/open/blocked/completed; no IDs de etapa ni lista de impedimentos. | Abierta |
| Puntualidad vigente | Selector | No | Estado frente al compromiso actual. | Todas/on_time/late/pending/overdue. | Vencida |

**Ejemplo guiado:** complete filtros coherentes, Aplicar filtros; Limpiar filtros restaura
alcance autorizado. Lea denominador/avance/tasa de cierre/puntualidad original y vigente/
reprogramaciones/retraso y tablas equivalentes a graficas. Paginas 5/10/20/50 por panel.
**Errores comunes:** 422 fechas incompletas/invertidas, 404 departamento fuera de alcance,
413 cohorte >10000 tareas o serie >1200 meses: acote, nunca truncar silenciosamente.
Vacios son Sin datos/null, no cero falso. Cada endpoint tiene corte propio, no asumir una
foto atomica compartida entre resumen/serie/export consultados en momentos distintos.

#### Exportar tareas: CSV / JSON

**Para que sirve:** descargar tareas de los filtros **aplicados**, no solo pagina visible.
**Acceso y requisitos:** Exports activo/permiso/alcance/limites BD. Fuentes:
[menu](src/app/shared/export-menu.ts), [export](backend/app/services/exports.py).

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CSV / JSON | Menu de Exportar | Si al descargar | Formato de archivo generado. | No input de ruta, nombre, filas, password o motivo; filtros aplicados automaticamente. Limite export_max_rows y bytes menor entre 16MiB y politica. | CSV para revision autorizada |

**Ejemplo guiado:** Aplicar filtros, Exportar/CSV o JSON, descargue y mantenga archivo
privado. CSV neutraliza celdas interpretables como formulas; auditoria es obligatoria y
falla cerrado. **Errores comunes:** 413 exceso filas/bytes, 409 limite/config incompleto,
403 scope; cambiar pagina no reduce cohorte exportada. No usar un export como permiso
para publicar datos, ni llamarlo reporte PDF/XLSX: ese es apartado 27.

### 27. Evaluaciones y reportes ejecutivos

#### Evaluaciones: /evaluaciones y /evaluaciones/:id

**Para que sirve:** foto departamental versionada con conclusion gerencial y final
inmutable. **Acceso y requisitos:** Evaluaciones activo; Admin/Gerente gestionan; Lider
solo finales de su departamento; Colaborador no accede. Fuentes:
[UI](src/app/operations/evaluations.page.ts), [schema](backend/app/schemas/analytics.py),
[reglas](backend/app/services/evaluations.py).

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Plan | Selector de filtro | No | Filtrar evaluaciones. | Plan visible/Todos; no modifica corte. | Plan documental |
| Departamento | Selector de filtro | No | Filtrar scope. | Alcance autorizado, Lider propio. | Operaciones de Ejemplo |
| Estado | Selector de filtro | No | Borrador/Final. | Admin/Gerente borrador/final; Lider solo final, incluso Todos los permitidos. | Final |
| Plan | Selector en Crear evaluacion departamental | Si | Padre de evaluacion. | Plan visible existente; periodo contenido en plan; no input de evaluador. | Plan documental |
| Departamento | Selector en Crear evaluacion departamental | Si | Departamento evaluado. | Existente/autorizado; cohorte del plan y departamento. | Operaciones de Ejemplo |
| Inicio inclusivo | Fecha en Crear | Si | Inicio de cohorte original. | ISO real; inicio<=fin/dentro de plan; no overlaps con otra evaluacion del mismo plan/depto, incluso borrador. | `2027-01-01` si plan lo contiene |
| Fin inclusivo | Fecha en Crear | Si | Fin de cohorte original. | Inclusivo/contencion; crear borrador puede periodo en curso o cohorte vacia, finalizar no. | `2027-01-31` |
| Conclusion gerencial | Area de texto en Finalizar evaluacion | Si | Conclusion del final sellado. | 10 a 4000; expected_version automatico; sin password ni Motivo distinto. | `El periodo concluyo con la revision documental registrada; se conserva el corte para seguimiento gerencial.` |

**Ejemplo guiado:** Crear evaluacion/plan/departamento/fechas/Guardar sin motivo/password;
revise foto/detalle. Recalcular corte abre confirmacion **sin inputs** y sustituye solo
foto de borrador por lo conocido ahora. Finalizar/conclusion/Guardar recalcula otra vez
y sella; fin debe ser anterior a hoy en zona oficial y nuevo corte no vacio. Cambios
posteriores de tareas no reescriben final. **Errores comunes:** 422 intervalo, 409
solapamiento/version/EVALUATION_NOT_FINALIZABLE/EVALUATION_FINAL. No editar fechas,
evaluador, formula, items o conclusion de un final ni inventar boton de eliminar.

#### Exportar evaluacion final: CSV / JSON

**Para que sirve:** descargar foto final autorizada, no tareas actuales. **Acceso y
requisitos:** Exports activo/permiso; Admin/Gerente o Lider final de departamento.
**Campos:** menu CSV / JSON del apartado 26, sin inputs extra; ID de evaluacion automatico.
**Ejemplo guiado:** abra final, Exportar/formato; limites filas/bytes/auditoria conservados.
**Errores comunes:** 409 EVALUATION_NOT_FINAL, 404 fuera de alcance, 413 exceso; no se
exporta un borrador por cambiar su URL ni se mezcla final con nuevos hechos.

#### Reportes ejecutivos: /reportes-ejecutivos

**Para que sirve:** PDF/XLSX de evaluacion final, con corte/formula/zona/conclusion y
tareas selladas, no nueva evaluacion. **Acceso y requisitos:** Reportes ejecutivos +
Evaluaciones + Exports activos; Admin/Gerente/Lider con exports:read y final visible.
Admin consulta reportes en alcance; Gerente/Lider solo los propios, Lider departamento.
Requiere boveda disponible para resultado cifrado, no agente de backup ni password en UI.
Fuentes: [UI](src/app/operations/bulk.page.ts), [schema](backend/app/schemas/bulk.py),
[reglas](backend/app/services/executive_reports.py).

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Evaluacion final | Selector en Generar reporte ejecutivo | Si | Foto fuente. | Solo final autorizado; UI periodo + ID, no nombre nuevo ni campos de fecha editables. | Final del periodo documental autorizado |
| Formato | Selector | Si | Salida ejecutiva. | PDF / XLSX; no CSV/JSON en este modal. | PDF |
| Motivo | Area de texto | Si | Justificar generacion auditada. | UI 10 a 1000; schema 10 a 2000. Idempotencia automatica, no input de ruta/archivo/clave. | `Generar el reporte del final autorizado para revision gerencial privada.` |

**Ejemplo guiado:** Generar reporte/evaluacion/formato/motivo/Generar; revise foto/zona/
filas/vigencia y Descargar reporte. Generacion prepara resultado cifrado de items finales,
descarga comprueba hash/tamano/alcance y audita; expira una hora desde generacion.
**Errores comunes:** 409 final no disponible/REPORT_EXPIRED/idempotencia/configuracion,
413 filas >export_max_rows o bytes >menor entre 16MiB/politica; 503 boveda/integridad.
Descarga no tiene inputs; no editar PDF/XLSX y presentarlo como foto original OCOTE.
XLSX generado tiene hojas OCOTE/Contexto: **no** es plantilla de importacion de una hoja.

### 28. Importaciones: /importaciones

**Para que sirve:** crear lote nuevo CSV/XLSX mediante Analizar -> Simular -> Confirmar;
no actualizacion masiva por coincidencia de titulo/UUID. **Acceso y requisitos:** Imports
activo/configuracion/boveda/validador activo; Admin planes/objetivos/tareas, Gerente
planes/objetivos, Lider tareas de departamento, Colaborador no accede. Historial: Admin
en alcance, otros solo propios y tipo/departamento autorizado. Fuentes:
[UI y destinos](src/app/operations/bulk.page.ts), [schema](backend/app/schemas/bulk.py),
[pipeline](backend/app/services/bulk.py), [archivo](backend/app/core/tabular.py).

#### Nuevo archivo: Entidad, Seleccionar archivo y Analizar archivo

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Entidad | Selector | Si | Un tipo por lote. | Planes/Objetivos/Tareas segun rol; no subtareas/usuarios/catalogos/evaluaciones. | Planes |
| Seleccionar archivo | Boton y file picker de un archivo | Si | Fuente CSV/XLSX. | Extension .csv/.xlsx, no vacio, UI <=10485760 bytes, servidor limite import_max_bytes <=10MiB y filas import_max_rows <=1000; validador activo obligatorio. | `planes-practica.csv` sintetico autorizado |
| Motivo | Area de texto | Si | Justificar staging del lote. | UI 10 a 1000; schema 10 a 2000; no password, base64 manual o ID de lote. | `Analizar un lote sintetico autorizado para practicar el flujo de importacion.` |

**Ejemplo guiado:** Nuevo archivo/Entidad/Seleccionar archivo/Motivo/Analizar archivo;
UI deriva formato/base64/idempotencia, servidor escanea/analiza/cifra staging, no crea
planes/tareas todavia. Vigencia una hora; maximo 5 lotes activos no vencidos por actor.
**Errores comunes:** 413 limites, 415 estructura/scanner, 422 encoding/archivo, 429 limite
de lotes/frecuencia, 503 boveda/validador; renombrar .xls/.xlsm a .xlsx no lo convierte.

#### Preparar tabla: restricciones de archivo y celda

- CSV UTF-8 (BOM UTF-8 admitido), separador coma/quoting CSV correcto; primera fila son
	encabezados unicos no vacios, recortados, 1 a 160 caracteres; 1 a 100 columnas.
- Al menos una fila de datos, todas con mismo numero de columnas; maximo configurado
	<=1000 filas y <=100000 celdas incluyendo encabezado. Celdas de texto <=10000, sin
	NUL/controles no admitidos; no formulas ni valores detectados como formula.
- XLSX real ZIP: exactamente una hoja visible, sin formulas/celdas combinadas/nombres
	definidos/macros/enlaces externos/ActiveX/objetos incrustados/conexiones/DTD/entidades.
	No cifrado, symlinks, rutas absolutas/traversal/backslash ni compresion distinta de
	almacenada/deflate; <=1024 entradas, expansion <=64MiB y ratios <=100 global/por entrada.
	StructuralOnly ademas limita <=1000 entradas y expansion <=32MiB: manda el mas estricto.
- Fechas Excel nativas sin hora se convierten a ISO; una fecha/hora con componente hora
	no satisface fecha civil. Texto ISO `YYYY-MM-DD` evita ambiguedad regional; numeros/
	booleanos de celda se normalizan como texto para validar destino. No formulas para IDs.

#### Asignacion de columnas y Motivo de simulacion

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Cada encabezado del archivo (un selector independiente por columna) | Selector de destino | Al menos uno; deben cubrir campos requeridos | Mapear esa columna, no editar su contenido. | Sin asignar omite columna; destinos permitidos segun Entidad; no dos columnas al mismo destino; API mapping 1 a 100 entradas. | Encabezado `Titulo` -> Titulo |
| Motivo de simulacion | Area de texto | Si | Auditar dry-run de mapeo. | UI 10 a 1000/schema 10 a 2000; maximo 10 simulaciones por lote; expected_version automatico. | `Simular el mapeo seleccionado y comprobar todas las filas antes de crear.` |

Cada selector tiene el nombre real de su encabezado, **no** un input fijo adicional por
destino. Esta tabla explica separadamente **todas** sus opciones y el valor de cada
columna correspondiente; no omite columnas arbitrarias con una supuesta etiqueta fija.

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Titulo (title) | Destino del selector por encabezado | Si en las tres entidades | Nombre del registro nuevo. | 1 a 200; columna incluida y no vacia; no sustituye UUID padre. | `Plan documental de practica` |
| Descripcion (description) | Destino de selector en Objetivos/Tareas | No | Texto descriptivo nuevo. | <=10000; omitida usa vacio; no disponible para Plan. | `Revision sintetica autorizada` |
| Inicio (start_date) | Destino de selector | Si en las tres | Fecha civil inicial. | ISO real, <=Compromiso, contencion padre para objetivo/tarea. | `2027-01-01` |
| Compromiso (due_date) | Destino de selector | Si en las tres | Fecha vigente inicial. | ISO real; en Tarea tambien fija original_due_date; no cambia original anterior. | `2027-01-31` |
| Horizonte (horizon_type) | Destino en Planes/Objetivos | Si en Planes/Objetivos | Tipo de periodo. | annual/semiannual/quarterly/monthly/custom activo; no disponible en Tarea. | `monthly` |
| ID del plan (annual_plan_id) | Destino solo Objetivos | Si en Objetivos | Plan padre existente. | UUID real/autorizado, plan abierto; no nombre, ID del lote ni referencia a fila nueva del mismo lote. | [ID autorizado del plan abierto] |
| ID del departamento (department_id) | Destino solo Objetivos | Si en Objetivos | Scope del objetivo. | UUID existente/activo/autorizado; no nombre de departamento. | [ID autorizado del departamento] |
| ID del objetivo (objective_id) | Destino solo Tareas | Si en Tareas | Padre existente. | UUID visible con plan **activo**, fechas contenidas; Lider propio depto. | [ID autorizado del objetivo] |
| ID del responsable (assignee_id) | Destino solo Tareas | Si en Tareas | Responsable de tarea. | UUID activo/no Gerente/mismo depto; no display_name/email. | [ID autorizado del responsable] |
| ID de prioridad (priority_id) | Destino solo Tareas | No en archivo | Prioridad existente. | UUID activo si informado; vacio/omitido usa Normal activa configurada, no inventa catalogo. | [ID autorizado de prioridad activa] |
| Campos personalizados (JSON) (custom_fields) | Destino de selector | Segun required_on_create | Valores por definicion. | Objeto JSON de IDs reales de definicion a valores tipados, <=50; flags/scope/opciones/required vigentes, tipos del apartado 21. No Python, texto si/no o JSON null para requerido. | Objeto aprobado de valores de practica, o Sin asignar si no requerido |
| IDs de etiquetas (JSON) (tag_ids) | Destino de selector | No | Tags iniciales. | Array JSON <=100 IDs unicos activos/aplicables; Tags flag; [] vacio si columna presente. No etiquetas por nombre. | `[]` para no asociar tags |

**Ejemplo guiado de practica sin IDs de personas:** CSV de planes, solo en entorno y
alcance autorizado; crear Plan no activa negocio ni inserta catalogos de configuracion.

```csv
Titulo,Inicio,Compromiso,Horizonte
Plan documental de practica,2027-01-01,2027-01-31,monthly
```

Mapee Titulo->Titulo, Inicio->Inicio, Compromiso->Compromiso, Horizonte->Horizonte;
Motivo de simulacion/Simular lote. Si hay campos obligatorios al crear, el ejemplo necesita
sus valores autorizados: no es bypass. Revise **cada fila**, titulo/periodo normalizado,
columna/error y Datos para soporte; solo Simulacion valida habilita Confirmar lote.
**Errores comunes:** 422 IMPORT_MAPPING_INVALID/IMPORT_METADATA_INVALID/INVALID_FIELD,
fila con UUID/scope/fecha/campo requerido invalido; corrija mapeo y resimule si fuente
sirve, o Nuevo archivo con fuente corregida. No hay input para editar celda dentro de UI.

#### Confirmar lote y consultar historial

| Campo en pantalla | Tipo de control | Obligatorio | Para que sirve | Reglas y restricciones exactas | Ejemplo de llenado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Motivo en Confirmar lote de [N] registros | Area de texto en confirmacion | Si | Autorizar creacion auditada. | 10 a 1000 UI/10 a 2000 schema; version/preview_hash/idempotencia automaticos, no checkbox/password. Lote previewed, sin errores y no vencido. | `Confirmar las filas validas del lote sintetico previamente revisado.` |

**Ejemplo guiado:** Simulacion valida/Confirmar lote/Motivo/Confirmar lote. Servidor
desencripta/verifica archivo y revalida filas/configuracion/roles/referencias bloqueadas;
si una falla, **ningun** registro del lote se crea. Confirmado conserva IDs/historia;
planes nuevos son borradores, tareas etapa inicial/originales propios; no activacion,
asignacion diferente o cierre automatico. Historial/Abrir lote/paginacion readonly, no
filtro de entidad/estado/fecha inventado; Nuevo archivo inicia otra carga.
**Errores comunes:** 409 IMPORT_PREVIEW_STALE/version/idempotencia/lote vencido; no repetir
ciegamente Confirmar para duplicar datos. Descartar cambios y recargar desbloquea 409 y
obliga revisar version/configuracion; resimule si vigente. Maximo 10 simulaciones y una
hora de staging, no renovacion silenciosa. 503 integridad/boveda no autoriza crear directo.

## Cierre de uso y limites de esta referencia

La preparacion es explicita: configuracion/catalogos/politica y permisos reales primero;
modulos opcionales solo para la funcion que habilitan; Guardar/Probar/Activar donde existe
ese flujo, no en todos los formularios. Una accion terminada requiere mensaje/respuesta
verificable y estado actualizado, no solo boton pulsado o ejemplo copiado.

Este manual fue contrastado estaticamente con formularios, schemas y servicios del
checkout indicado al inicio, incluidos sus cambios locales existentes. No acredita que
un proveedor, antivirus, agente, SMTP, SSO, archivo real, instalacion o BD de cliente este
disponible/homologado, ni autoriza instalar/migrar/activar/publicar por si mismo. Ejemplos
son orientativos y solo para practica autorizada; no sustituyen identidad, secretos,
aprobacion de red, consentimientos, roles o decisiones humanas del operador.
