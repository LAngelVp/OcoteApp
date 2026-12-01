#ifndef DesktopVersion
  #define DesktopVersion "1.2.0"
#endif
#ifndef ReleaseZip
  #error ReleaseZip debe apuntar al mismo ocote-vX.Y.Z.zip firmado del canal web
#endif
#ifndef ReleaseSignature
  #error ReleaseSignature es obligatoria
#endif
#ifndef ReleasePublicKey
  #error ReleasePublicKey es obligatoria y debe estar aprobada por canal independiente
#endif
#ifndef ClientLauncher
  #error ClientLauncher debe apuntar a ocote-cliente.cmd aprobado
#endif
#define DesktopSource AddBackslash(SourcePath) + ".."
#define PayloadSource DesktopSource + "\build\payload"

[Setup]
AppId={{8E2EDCF7-C6E6-4567-8E61-CA1316C6F011}
AppName=OCOTE
AppVersion={#DesktopVersion}
DefaultDirName={localappdata}\Programs\OCOTE Desktop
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

[Files]
Source: "{#DesktopSource}\launcher.py"; DestDir: "{app}\desktop"; Flags: ignoreversion
Source: "{#DesktopSource}\runtime_host.py"; DestDir: "{app}\desktop"; Flags: ignoreversion
Source: "{#DesktopSource}\ocote_desktop.pyw"; DestDir: "{app}\desktop"; Flags: ignoreversion
Source: "{#DesktopSource}\assets\ocote.ico"; DestDir: "{app}\desktop\assets"; Flags: ignoreversion
Source: "{#PayloadSource}\*"; DestDir: "{app}\release"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#ReleaseZip}"; DestDir: "{app}\delivery"; Flags: ignoreversion
Source: "{#ReleaseSignature}"; DestDir: "{app}\delivery"; Flags: ignoreversion
Source: "{#ReleasePublicKey}"; DestDir: "{app}\delivery"; DestName: "ocote-release-public.pem"; Flags: ignoreversion
Source: "{#ClientLauncher}"; DestDir: "{app}\delivery"; DestName: "ocote-cliente.cmd"; Flags: ignoreversion

[Icons]
Name: "{autodesktop}\OCOTE"; Filename: "{code:PythonW}"; Parameters: """{app}\desktop\ocote_desktop.pyw"""; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"
Name: "{group}\OCOTE"; Filename: "{code:PythonW}"; Parameters: """{app}\desktop\ocote_desktop.pyw"""; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"
Name: "{group}\Configurar OCOTE"; Filename: "{code:PythonW}"; Parameters: """{app}\desktop\ocote_desktop.pyw"" --configure"; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"

[Run]
Filename: "{code:PythonW}"; Parameters: """{app}\desktop\ocote_desktop.pyw"" --configure"; Description: "Configurar OCOTE escritorio"; Flags: postinstall nowait skipifsilent

[Code]
function PythonW(Param: String): String;
var
  Base: String;
begin
  Result := '';
  if RegQueryStringValue(HKCU, 'Software\Python\PythonCore\3.12\InstallPath', '', Base) or
     RegQueryStringValue(HKLM, 'Software\Python\PythonCore\3.12\InstallPath', '', Base) then
    Result := AddBackslash(Base) + 'pythonw.exe';
end;

function InitializeSetup(): Boolean;
begin
  Result := FileExists(PythonW(''));
  if not Result then
    MsgBox('Instala Python 3.12 x64 con tkinter y pythonw antes de continuar. No se descargan componentes automaticamente.', mbError, MB_OK);
end;