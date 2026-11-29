#define AppVersion "0.3.0"

[Setup]
AppId=Orch
AppName=Orch
AppVersion={#AppVersion}
DefaultDirName={localappdata}\Programs\Orch
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64
ChangesEnvironment=yes
ChangesAssociations=yes
SetupIconFile=orch.ico
UninstallDisplayIcon={app}\orch-desk.exe
OutputDir=..\dist
OutputBaseFilename=Orch-Setup-{#AppVersion}-win64
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "创建桌面快捷方式"; Flags: unchecked
Name: "contextmenu"; Description: "添加文件夹右键菜单"; Flags: unchecked

[Files]
Source: "..\dist\Orch\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{userprograms}\Orch"; Filename: "{app}\orch-desk.exe"; WorkingDir: "{app}"
Name: "{userdesktop}\Orch"; Filename: "{app}\orch-desk.exe"; WorkingDir: "{app}"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\OrchDesk"; ValueType: string; ValueData: "在 Orch 中打开指挥台"; Flags: uninsdeletekey; Tasks: contextmenu
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\OrchDesk"; ValueType: string; ValueName: "Icon"; ValueData: "{app}\orch-desk.exe"; Tasks: contextmenu
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\OrchDesk\command"; ValueType: string; ValueData: """{app}\orch-desk.exe"" --root ""%V"""; Tasks: contextmenu
Root: HKCU; Subkey: "Software\Classes\Directory\shell\OrchDesk"; ValueType: string; ValueData: "在 Orch 中打开指挥台"; Flags: uninsdeletekey; Tasks: contextmenu
Root: HKCU; Subkey: "Software\Classes\Directory\shell\OrchDesk"; ValueType: string; ValueName: "Icon"; ValueData: "{app}\orch-desk.exe"; Tasks: contextmenu
Root: HKCU; Subkey: "Software\Classes\Directory\shell\OrchDesk\command"; ValueType: string; ValueData: """{app}\orch-desk.exe"" --root ""%1"""; Tasks: contextmenu

[Code]
const
  UserEnvironment = 'Environment';
  WebView2Key = 'Software\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}';

function ExpandEnvironmentStrings(
  const Source: String; Dest: String; Size: Cardinal): Cardinal;
  external 'ExpandEnvironmentStringsW@kernel32.dll stdcall';

function NormalizePathEntry(Value: String): String;
var
  Expanded: String;
  Capacity, Count: Cardinal;
begin
  Value := Trim(Value);
  if (Length(Value) >= 2) and (Value[1] = '"') and (Value[Length(Value)] = '"') then
    Value := Copy(Value, 2, Length(Value) - 2);
  if Pos('%', Value) > 0 then
  begin
    Capacity := ExpandEnvironmentStrings(Value, '', 0);
    if Capacity > 0 then
    begin
      SetLength(Expanded, Capacity);
      Count := ExpandEnvironmentStrings(Value, Expanded, Capacity);
      if (Count > 0) and (Count <= Capacity) then
        Value := Copy(Expanded, 1, Count - 1);
    end;
  end;
  StringChangeEx(Value, '/', '\', True);
  Result := RemoveBackslashUnlessRoot(Value);
end;

procedure UpdateUserPath(Adding: Boolean);
var
  Current, AppDir, Target, Remaining, Entry, Kept: String;
  Separator, KeptCount: Integer;
  Matched: Boolean;
begin
  if not RegQueryStringValue(HKCU, UserEnvironment, 'Path', Current) then
    Current := '';
  AppDir := ExpandConstant('{app}');
  Target := NormalizePathEntry(AppDir);
  Remaining := Current;
  Matched := False;
  KeptCount := 0;
  repeat
    Separator := Pos(';', Remaining);
    if Separator > 0 then
    begin
      Entry := Copy(Remaining, 1, Separator - 1);
      Delete(Remaining, 1, Separator);
    end
    else
      Entry := Remaining;

    if CompareText(NormalizePathEntry(Entry), Target) = 0 then
      Matched := True
    else
    begin
      if KeptCount > 0 then
        Kept := Kept + ';';
      Kept := Kept + Entry;
      KeptCount := KeptCount + 1;
    end;
  until Separator = 0;

  if Adding then
  begin
    if Matched then
      Exit;
    if Current <> '' then
      Current := Current + ';';
    if not RegWriteExpandStringValue(HKCU, UserEnvironment, 'Path', Current + AppDir) then
      RaiseException('无法更新当前用户的 PATH。');
  end
  else if Matched then
  begin
    if KeptCount = 0 then
    begin
      if not RegDeleteValue(HKCU, UserEnvironment, 'Path') then
        Log('无法删除当前用户的 PATH 值。');
    end
    else if not RegWriteExpandStringValue(HKCU, UserEnvironment, 'Path', Kept) then
      Log('无法从当前用户的 PATH 移除 Orch。');
  end;
end;

function HasWebView2(Root: Integer): Boolean;
var
  Version: String;
begin
  Result := RegQueryStringValue(Root, WebView2Key, 'pv', Version)
    and (Trim(Version) <> '') and (Trim(Version) <> '0.0.0.0');
end;

function InitializeSetup(): Boolean;
begin
  if not (HasWebView2(HKLM32) or HasWebView2(HKCU)) then
    SuppressibleMsgBox(
      '未检测到 Microsoft Edge WebView2 Runtime。请前往微软官网下载并安装，再打开 Orch 指挥台。'
      + #13#10 + #13#10 + 'https://developer.microsoft.com/microsoft-edge/webview2/',
      mbInformation, MB_OK, IDOK);
  Result := True;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then
    UpdateUserPath(True);
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
begin
  if CurUninstallStep = usUninstall then
    UpdateUserPath(False);
end;
