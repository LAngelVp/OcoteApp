# Empaquetado OCOTE

**Entregable final local rc23:**
[acta47](../docs/03-estado-actual-y-roadmap.md#47-ciclo-desktop-y-actualizaciones-sucesivas-2026-12-04)
registra pipeline completo y verificacion independiente Ed25519/SHA256/fuentes. Salida
OCOTE-Releases/v1.2.0-rc23/desktop, sin commit/publicacion/Authenticode. Ciclo Inno local
aprobado y PG0 final1033/111 omitidas/13 advertencias/Ruff/pip en verde. Para otra entrega
usar otra version no existente; no sobrescribir rc23 ni modificar fuentes durante build.
Documentacion final posterior no altera ZIP, EXE, proof ni firmas aprobados.

**Cierre local de ciclo:** Inno/SQL desechables aprobaron instalacion, dos upgrades,
reparacion/desinstalacion/reinstalacion con preservacion y cero fallas; [acta47](../docs/03-estado-actual-y-roadmap.md#47-ciclo-desktop-y-actualizaciones-sucesivas-2026-12-04).
rc22 fue rechazado por huella cambiante en payload y se conserva, no se sobrescribe.
Usar candidato nuevo rc23 y no modificar fuentes/tareas/metadata mientras construye.
No relajar Git/huella/proof/firma por ese fallo. Documentos de cierre posteriores se
registran separados del artefacto aprobado, sin reescribir manifest o firmas.

**Build Desktop sin commit autorizado (2026-12-04):**
[acta47](../docs/03-estado-actual-y-roadmap.md#47-ciclo-desktop-y-actualizaciones-sucesivas-2026-12-04).
bash packaging/build-desktop.sh VERSION_RC --working-tree-pilot admite solo piloto
autorizado. Modo normal mantiene Git limpio. El piloto exige huella de fuentes estable
por etapa, cache por esa huella y proof firmado que declara working-tree-pilot;
HEAD sigue siendo referencia, no se afirma que incluya los cambios. No keygen/commit/push,
cambio de pins ni sobrescritura. Helper temporal reducido conserva runtime instalado
completo. LifecycleRoot/LifecycleId son solo para ensayo aislado sin accesos/GUI,
nunca para entregar al operador. Ciclo Inno completo en curso, no aprobado por PG0.

**Build fail-closed y firma EXE:** [acta44](../docs/03-estado-actual-y-roadmap.md#44-build-desktop-fail-closed-y-firma-del-instalador-2026-12-03).
El cache IDE .sf no debe estar versionado. Git limpio/HEAD estable se comprueban por etapa;
errores y failed.json identifican la etapa sin divulgar archivos. Desktop agrega
OCOTE-Setup.exe.sig Ed25519 y build-proof.json vinculados a EXE/version/commit/huella,
fuentes desktop e inventarios del payload con bytecode checked-hash comprobado. Copia solo
la clave publica a la salida y verifica la firma/EXE.sha256 antes de promover. La firma es
desprendida, no Authenticode; no se ejecuta el EXE ni se modifica la custodia.

**Cobertura del payload:** prepare_payload.py exige los seis modulos desktop de arranque/mantenimiento y copia todos los .py/.pyw de esa raiz, con inventario/ancla. build-desktop usa ese builder, no otra lista fija. ISCC exige helper/managed_update presentes y PrepareToInstall extrae soporte del instalador nuevo, no de una app anterior. Ver [acta41](../docs/03-estado-actual-y-roadmap.md#41-payload-desktop-completo-y-compilacion-iscc-real-2026-12-02). La prueba ahora compila con ISCC7 real en temporal; no ejecuta el EXE ni homologa instalacion cliente. Usar version/cache/payload nuevos, no renombrar rc7.

**Version y actualizacion desktop:** package ahora firma application_version; estos scripts pasan la version exacta automaticamente. El launcher compara carpeta/version firmada y ancla durable previa, no acepta downgrade ni ZIP antiguo renombrado. Igual version solo mismo artefacto para reparar binarios. Ver [recorrido desktop](../desktop/README.md#cambiar-de-version-sin-perder-estado) y [acta38](../docs/03-estado-actual-y-roadmap.md#38-revinculacion-y-actualizacion-gestionada-de-desktop-2026-12-02). El ZIP incluye delivery_desktop.py para ejecutar upgrade/reopen desde el nuevo release verificado; no se empaquetan credenciales.

Inno usa AppId/accesos por version y bloquea procesos gestionados antes de instalar/desinstalar. No actualiza datos por copiar el EXE: el asistente del primer arranque ejecuta el protocolo de release cuando hay sellado. Una salida o cache creada antes de estos cambios necesita otra version y gates nuevos; no editar su manifiesto o ancla para reutilizarla. Ruff.toml de esta carpeta extiende la politica backend existente, no agrega deps ni cambia locks.

Esta carpeta es la fuente versionada de las herramientas. OCOTE-Releases solo guarda insumos,
trabajo de construccion y entregables; borrarla no elimina los scripts. No contiene Python,
wheels, EXE, certificados ni claves. No modifica scripts/, migraciones, logos o locks.

## Preparar Insumos

Desde ocoteApp en Git Bash, con backend/.venv Python3.13.12 x64 y el lock instalado:

```bash
bash packaging/prepare-offline-inputs.sh
```

Prepara ~/OCOTE-Releases/offline-inputs/python31312: Python limpio/Tcl-Tk8.6.15,60 wheels
exactas del lock Windows313, licencias originales e inventarios/huellas. Prueba una ventana Tk
oculta usando solo la copia y bloquea si faltan licencias, hashes, version o autonomia.
Requiere acceso a PyPI y, si faltan terminos locales, al tag fijo de Tcl/Tk en GitHub.

Si ya existe, se detiene sin cambiarla. --force prepara y valida otra copia antes de promoverla,
conservando la anterior como python31312.previous-<UUID>. Solo acepta reemplazar insumos313
identificados; --inputs permite elegir un destino nuevo fuera del repositorio.

```bash
bash packaging/prepare-offline-inputs.sh --force
bash packaging/prepare-offline-inputs.sh --inputs "C:/OCOTE-Inputs/python31312"
```

Estos son comandos alternativos, no una secuencia. Los insumos siguen marcados pilot_only=true
y production_approved=false. Copiar Python corporativo y tener licencias no homologa redistribucion.

## Generar Entregas

Se requiere Git limpio dentro de ocoteApp, dependencias revisadas, claves Ed25519 existentes
signing-private.pem/signing-public.pem bajo OCOTE_SIGNING_DIR o
%LOCALAPPDATA%/OCOTE/release-signing y una version nueva. Nunca se ejecuta keygen.

```bash
bash packaging/build-web.sh v1.2.0-rc4
bash packaging/build-desktop.sh v1.2.0-rc4
```

Cada comando es una operacion autorizada separada. Web crea version/web con ZIP/SIG/publica,
ocote-web-instalar.cmd, ocote-cliente.cmd de compatibilidad y SHA256SUMS.txt. El verificador
incrusta la publica vigente y el bootstrap de esta carpeta; necesita Python313/cryptography
confiable previos en el servidor y comprueba firma/target antes de extraer. Sus acciones son
instalar, plantillas, actualizar y reabrir; no configura servicios ni reinicia la API por si solo.

Desktop verifica los insumos, usa el ZIP firmado de la misma version/commit/ancla o genera
uno, prepara el payload y llama Inno Setup7 con Spanish.isl, DesktopVersion y OfflinePayload.
OCOTE_ISCC permite indicar el compilador aprobado; OCOTE_OFFLINE_INPUTS elige otra carpeta
de insumos. Guarda EXE/huella en version/desktop, sin instalar ni ejecutar el EXE. Mientras
los insumos sean piloto, solo admite -rc\*. Salidas/caches parciales no se sobrescriben.

No se crean commits, tags ni publicaciones. Una firma Windows posterior cambia el EXE:
calcular y aprobar otra vez su huella final. Firma/redistribucion/piloto/operacion requieren
sus aprobaciones; el [protocolo de actualizacion](../docs/05-paquetizacion-instalacion-y-actualizaciones.md#7-actualizacion-controlada)
se conserva. Nunca incluir datos vivos, credenciales o llaves privadas en Git o entregas.
