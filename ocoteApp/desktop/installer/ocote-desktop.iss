#ifndef DesktopVersion
  #define DesktopVersion "1.2.0"
#endif
#ifndef OfflinePayload
  #error OfflinePayload debe apuntar a una salida offline completa y verificada de prepare_payload.py
#endif
#define DesktopSource AddBackslash(SourcePath) + ".."
#if !FileExists(OfflinePayload + "\desktop\installer_maintenance.py") || !FileExists(OfflinePayload + "\desktop\managed_update.py")
  #error Falta el helper desktop autocontenido; regenerar payload con prepare_payload.py
#endif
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
AppId=OCOTE.Desktop
AppName=OCOTE
AppVersion={#DesktopVersion}
DefaultDirName={localappdata}\Programs\OCOTE Desktop
DisableDirPage=yes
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
Source: "{#OfflinePayload}\python\*"; DestDir: "{tmp}\ocote-maintenance\python"; Flags: dontcopy recursesubdirs createallsubdirs
Source: "{#OfflinePayload}\desktop\*"; DestDir: "{tmp}\ocote-maintenance\desktop"; Flags: dontcopy recursesubdirs createallsubdirs
Source: "{#OfflinePayload}\delivery\*"; DestDir: "{tmp}\ocote-maintenance\delivery"; Flags: dontcopy recursesubdirs createallsubdirs
Source: "{#OfflinePayload}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autodesktop}\OCOTE"; Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"""; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"
Name: "{group}\OCOTE"; Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"""; WorkingDir: "{app}\desktop"; IconFilename: "{app}\desktop\assets\ocote.ico"

[Run]
Filename: "{app}\python\pythonw.exe"; Parameters: "-I -S -B ""{app}\desktop\ocote_desktop.pyw"""; Description: "Abrir OCOTE"; Flags: postinstall nowait skipifsilent

[Code]
var
  InstallerMutex: Integer;
  ProfileMode: TInputOptionWizardPage;
  MaintenanceCompleted: Boolean;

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

function RunMaintenance(Uninstalling: Boolean): Boolean;
var
  Python, Helper, Parameters, Payload, ReportPath: String;
  Report: AnsiString;
  ResultCode: Integer;
begin
  if Uninstalling then begin
    Python := ExpandConstant('{app}\python\python.exe');
    Helper := ExpandConstant('{app}\desktop\installer_maintenance.py');
    Parameters := '-I -B "' + Helper + '" uninstall';
  end else begin
    Payload := ExpandConstant('{tmp}\ocote-maintenance');
    ExtractTemporaryFiles('{tmp}\ocote-maintenance\python\*');
    ExtractTemporaryFiles('{tmp}\ocote-maintenance\desktop\*');
    ExtractTemporaryFiles('{tmp}\ocote-maintenance\delivery\*');
    Python := Payload + '\python\python.exe';
    Helper := Payload + '\desktop\installer_maintenance.py';
    Parameters := '-I -B "' + Helper + '" prepare --payload "' + Payload + '"';
    if ProfileMode.SelectedValueIndex = 1 then
      Parameters := Parameters + ' --clean';
  end;
  ReportPath := ExpandConstant('{tmp}\ocote-maintenance-result.txt');
  Parameters := Parameters + ' --report "' + ReportPath + '"';
  Result := False;
  if not FileExists(Python) or not FileExists(Helper) then begin
    MsgBox('Falta el helper firmado para cerrar OCOTE. Conserva los datos y solicita reparacion.', mbError, MB_OK);
    Exit;
  end;
  if Exec(Python, Parameters, '', SW_HIDE, ewWaitUntilTerminated, ResultCode) then
    Result := (ResultCode = 0) and not OwnedDesktopActive;
  if not Result then begin
    if LoadStringFromFile(ReportPath, Report) then
      MsgBox('Instalacion detenida: ' + String(Report), mbError, MB_OK)
    else
      MsgBox('No se completo el cierre seguro. No se forzo PostgreSQL; conserva los datos y consulta el log.', mbError, MB_OK);
  end;
end;

function InitializeSetup: Boolean;
begin
  InstallerMutex := CreateMutexW(0, False, 'Local\OCOTE-Desktop-Installer');
  Result := InstallerMutex <> 0;
end;

function InitializeUninstall: Boolean;
begin
  InstallerMutex := CreateMutexW(0, False, 'Local\OCOTE-Desktop-Installer');
  Result := (InstallerMutex <> 0) and RunMaintenance(True);
end;

procedure InitializeWizard;
begin
  ProfileMode := CreateInputOptionPage(wpWelcome, 'Instalacion de OCOTE',
    'Elige como continuar con los datos anteriores',
    'Actualizar conserva tus datos. Limpia crea un respaldo privado antes de iniciar desde cero.', True, False);
  ProfileMode.Add('Actualizar conservando mis datos y configuracion actual');
  ProfileMode.Add('Instalacion limpia desde cero (con respaldo de datos anteriores)');
  ProfileMode.SelectedValueIndex := 0;
end;

function ShouldSkipPage(PageID: Integer): Boolean;
begin
  Result := (PageID = ProfileMode.ID) and
    not DirExists(ExpandConstant('{localappdata}\OCOTE\desktop-installation')) and
    not FileExists(ExpandConstant('{localappdata}\OCOTE\desktop-config.json'));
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
  if not MaintenanceCompleted then begin
    MaintenanceCompleted := RunMaintenance(False);
    if not MaintenanceCompleted then
      Result := 'Instalacion cancelada: no se pudo cerrar o preparar OCOTE de forma segura.';
  end;
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
begin
  if (CurUninstallStep = usUninstall) and not RunMaintenance(True) then
    RaiseException('Desinstalacion bloqueada: OCOTE o PostgreSQL siguen activos.');
end;