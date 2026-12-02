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
AppId=OCOTE.Desktop.{#DesktopVersion}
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
Name: "{autodesktop}\OCOTE {#DesktopVersion}"; Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"""; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"
Name: "{group}\{#DesktopVersion}\OCOTE"; Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"""; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"
Name: "{group}\{#DesktopVersion}\Configurar OCOTE (avanzado)"; Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"" --configure"; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"
Name: "{group}\{#DesktopVersion}\Confiar CA local de OCOTE"; Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"" --trust-ca"; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"

[Run]
Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"""; Description: "Abrir OCOTE"; Flags: postinstall nowait skipifsilent

[Code]
var
  InstallerMutex: Integer;

function CreateMutexW(Attributes: Integer; InitialOwner: Boolean; Name: String): Integer;
  external 'CreateMutexW@kernel32.dll stdcall';
function CloseHandle(Handle: Integer): Boolean;
  external 'CloseHandle@kernel32.dll stdcall';

function OwnedDesktopActive: Boolean;
var
  Locator, Services, Processes, Process: Variant;
  Index: Integer;
  Image, CommandLine, ProgramsRoot, VersionsRoot: String;
begin
  Result := True;
  try
    ProgramsRoot := Lowercase(ExpandConstant('{localappdata}\Programs\OCOTE Desktop\'));
    VersionsRoot := Lowercase(ExpandConstant('{localappdata}\OCOTE\versions\'));
    Locator := CreateOleObject('WbemScripting.SWbemLocator');
    Services := Locator.ConnectServer('.', 'root\CIMV2');
    Processes := Services.ExecQuery('SELECT ExecutablePath,CommandLine FROM Win32_Process WHERE Name="python.exe" OR Name="pythonw.exe" OR Name="postgres.exe"');
    for Index := 0 to Processes.Count - 1 do begin
      Process := Processes.ItemIndex(Index);
      Image := '';
      CommandLine := '';
      if not VarIsNull(Process.ExecutablePath) then
        Image := Lowercase(Process.ExecutablePath);
      if not VarIsNull(Process.CommandLine) then
        CommandLine := Lowercase(Process.CommandLine);
      if (Image = '') and (CommandLine = '') then
        Exit;
      if (Pos(ProgramsRoot, Image) = 1) or (Pos(VersionsRoot, Image) = 1) or
         (Pos(ProgramsRoot, CommandLine) > 0) then
        Exit;
    end;
    Result := False;
  except
    Log('No se pudo verificar el cierre de OCOTE; instalacion bloqueada.');
  end;
end;

function ConfirmDesktopClosed: Boolean;
begin
  Result := not OwnedDesktopActive;
  if not Result then
    MsgBox('Cierra OCOTE y espera su cierre seguro antes de instalar o desinstalar. No se detuvo ningun proceso.', mbError, MB_OK);
end;

function InitializeSetup: Boolean;
begin
  Result := ConfirmDesktopClosed;
  if Result then begin
    InstallerMutex := CreateMutexW(0, False, 'Local\OCOTE-Desktop-Installer');
    Result := InstallerMutex <> 0;
  end;
end;

function InitializeUninstall: Boolean;
begin
  Result := ConfirmDesktopClosed;
  if Result then begin
    InstallerMutex := CreateMutexW(0, False, 'Local\OCOTE-Desktop-Installer');
    Result := InstallerMutex <> 0;
  end;
end;

procedure DeinitializeSetup;
begin
  if InstallerMutex <> 0 then CloseHandle(InstallerMutex);
end;

procedure CurStepChanged(NewStep: TSetupStep);
begin
  if (NewStep = ssPostInstall) and (InstallerMutex <> 0) then begin
    CloseHandle(InstallerMutex);
    InstallerMutex := 0;
  end;
end;

procedure DeinitializeUninstall;
begin
  if InstallerMutex <> 0 then CloseHandle(InstallerMutex);
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
begin
  Result := '';
  if OwnedDesktopActive then
    Result := 'OCOTE sigue abierto. Cierra la aplicacion y reintenta.';
end;