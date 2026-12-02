#ifndef DesktopVersion
  #define DesktopVersion "1.2.0"
#endif
#ifndef OfflinePayload
  #error OfflinePayload debe apuntar a una salida offline completa y verificada de prepare_payload.py
#endif
#define DesktopSource AddBackslash(SourcePath) + ".."
#if !FileExists(OfflinePayload + "\python\python313.dll")
  #error El payload offline requiere CPython 3.13.12 x64
#endif
#if !FileExists(OfflinePayload + "\desktop\offline-anchor.sha256")
  #error Falta la huella del bootstrap offline aprobado
#endif
#if FileExists(OfflinePayload + "\failed.json") || FileExists(OfflinePayload + "\building.json")
  #error No se puede distribuir un intento offline fallido o incompleto
#endif

[Setup]
AppId={{8E2EDCF7-C6E6-4567-8E61-CA1316C6F011}
AppName=OCOTE
AppVersion={#DesktopVersion}
DefaultDirName={localappdata}\Programs\OCOTE Desktop\{#DesktopVersion}
UsePreviousAppDir=no
DefaultGroupName=OCOTE
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir={#DesktopSource}\dist
OutputBaseFilename=OCOTE-Setup
SetupIconFile={#DesktopSource}\assets\ocote.ico
UninstallDisplayIcon={app}\desktop\assets\ocote.ico
Compression=lzma2
SolidCompression=yes
CloseApplications=no
RestartApplications=no
DisableProgramGroupPage=yes

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Files]
Source: "{#OfflinePayload}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autodesktop}\OCOTE"; Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"""; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"
Name: "{group}\OCOTE"; Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"""; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"
Name: "{group}\Configurar OCOTE (avanzado)"; Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"" --configure"; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"
Name: "{group}\Confiar CA local de OCOTE"; Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"" --trust-ca"; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"

[Run]
Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"""; Description: "Abrir OCOTE"; Flags: postinstall nowait skipifsilent