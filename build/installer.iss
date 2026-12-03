#ifndef AppVersion
  #error AppVersion is required. Run build.ps1 or pass /DAppVersion=major.minor.patch.
#endif

[Setup]
AppId=Orch
AppName=Orch
AppVersion={#AppVersion}
VersionInfoVersion={#AppVersion}
VersionInfoProductName=Orch
DefaultDirName={localappdata}\Programs\Orch
DisableProgramGroupPage=yes
DisableWelcomePage=no
PrivilegesRequired=lowest
ArchitecturesAllowed=x64os
ArchitecturesInstallIn64BitMode=x64os
ChangesEnvironment=yes
ChangesAssociations=yes
SetupIconFile=orch.ico
UninstallDisplayIcon={app}\orch-desk.exe
OutputDir=..\dist
OutputBaseFilename=Orch-Setup-{#AppVersion}-win64
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
WizardImageFile=wizard-side.bmp,wizard-side-2x.bmp
WizardSmallImageFile=wizard-small.bmp
LanguageDetectionMethod=uilanguage

[Languages]
Name: "chinesesimplified"; MessagesFile: "langs\ChineseSimplified.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Messages]
chinesesimplified.WelcomeLabel1=欢迎安装 Orch 指挥台
chinesesimplified.WelcomeLabel2=Orch 可以把多个 AI 命令行工具编成一个协作乐团：统一派活、分道接力、实时看看板。%n%n本程序只安装到当前用户目录，不需要管理员权限。点击「下一步」继续。
chinesesimplified.DiskSpaceMBLabel=约需 140 MB 磁盘空间。
english.WelcomeLabel1=Welcome to Orch Setup
english.WelcomeLabel2=Orch brings AI command-line tools together so you can dispatch tasks, hand work off between agents, and follow progress on a live dashboard.%n%nOrch installs for the current user and requires no administrator access. Click Next to continue.
english.DiskSpaceMBLabel=Setup needs about 140 MB of disk space.

[CustomMessages]
chinesesimplified.DesktopIcon=创建桌面快捷方式
chinesesimplified.UserPath=将 orch 命令加入当前用户的 PATH（可在任意终端直接运行 orch）
chinesesimplified.ContextMenu=添加文件夹右键菜单「在 Orch 中打开指挥台」
chinesesimplified.ContextLabel=在 Orch 中打开指挥台
chinesesimplified.WebViewTitle=当前系统尚未安装 Microsoft Edge WebView2 Runtime。
chinesesimplified.WebViewBody=你可以继续安装：安装后 Orch 会自动用默认浏览器打开看板；如果希望使用原生桌面窗口，请点击「是」前往微软官网下载 WebView2（约 2 MB 引导程序）。
chinesesimplified.WebViewYes=是（打开下载页）
chinesesimplified.WebViewNo=否（继续安装）
chinesesimplified.OpenDownloadFailed=无法打开 WebView2 下载页。可在默认浏览器中访问 %1。
chinesesimplified.RunOrch=立即启动 Orch 指挥台
chinesesimplified.OpenQuickStart=查看快速上手指南
chinesesimplified.UninstallTitle=卸载完成
chinesesimplified.UninstallBody=Orch 程序已卸载。是否同时清理本机的个人偏好与最近项目列表（%1）？不会删除你任何项目文件夹里的代码和记录。
chinesesimplified.UninstallKeep=否（保留）
chinesesimplified.UninstallClean=是（清理）
chinesesimplified.CleanFailed=无法清理个人偏好。关闭正在使用该目录的程序后，可以手动删除 %1。
chinesesimplified.PathFailed=无法更新当前用户的 PATH。请检查 Windows 环境变量设置。
english.DesktopIcon=Create a desktop shortcut
english.UserPath=Add orch to the current user's PATH so it can run from any terminal
english.ContextMenu=Add “Open Orch Dashboard Here” to the folder context menu
english.ContextLabel=Open Orch Dashboard Here
english.WebViewTitle=Microsoft Edge WebView2 Runtime is missing.
english.WebViewBody=You can continue setup and Orch will open the dashboard in your default browser. For a native desktop window, select Yes to visit Microsoft's WebView2 download page (about 2 MB for the bootstrapper).
english.WebViewYes=Yes (open download page)
english.WebViewNo=No (continue setup)
english.OpenDownloadFailed=The WebView2 download page could not be opened. Visit %1 in your browser.
english.RunOrch=Launch Orch Dashboard
english.OpenQuickStart=Open the Quick Start guide
english.UninstallTitle=Uninstall complete
english.UninstallBody=Orch has been uninstalled. Also remove your local preferences and recent projects list (%1)? Your code and records in project folders will be kept.
english.UninstallKeep=No (keep data)
english.UninstallClean=Yes (remove data)
english.CleanFailed=Could not remove local preferences. Close any programs using the folder and delete %1 manually.
english.PathFailed=Could not update the current user's PATH. Check your Windows environment variable settings.

[Tasks]
Name: "desktopicon"; Description: "{cm:DesktopIcon}"
Name: "userpath"; Description: "{cm:UserPath}"
Name: "contextmenu"; Description: "{cm:ContextMenu}"; Flags: unchecked

[Files]
Source: "..\dist\Orch\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{userprograms}\Orch"; Filename: "{app}\orch-desk.exe"; WorkingDir: "{app}"
Name: "{userdesktop}\Orch"; Filename: "{app}\orch-desk.exe"; WorkingDir: "{app}"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\OrchDesk"; ValueType: string; ValueData: "{cm:ContextLabel}"; Flags: uninsdeletekey; Tasks: contextmenu
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\OrchDesk"; ValueType: string; ValueName: "Icon"; ValueData: "{app}\orch-desk.exe"; Tasks: contextmenu
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\OrchDesk\command"; ValueType: string; ValueData: """{app}\orch-desk.exe"" --root ""%V"""; Tasks: contextmenu
Root: HKCU; Subkey: "Software\Classes\Directory\shell\OrchDesk"; ValueType: string; ValueData: "{cm:ContextLabel}"; Flags: uninsdeletekey; Tasks: contextmenu
Root: HKCU; Subkey: "Software\Classes\Directory\shell\OrchDesk"; ValueType: string; ValueName: "Icon"; ValueData: "{app}\orch-desk.exe"; Tasks: contextmenu
Root: HKCU; Subkey: "Software\Classes\Directory\shell\OrchDesk\command"; ValueType: string; ValueData: """{app}\orch-desk.exe"" --root ""%1"""; Tasks: contextmenu

[Run]
Filename: "{app}\orch-desk.exe"; WorkingDir: "{app}"; Description: "{cm:RunOrch}"; Flags: nowait postinstall skipifsilent
Filename: "{sys}\notepad.exe"; Parameters: """{app}\_internal\docs\QUICKSTART.md"""; Description: "{cm:OpenQuickStart}"; Flags: nowait postinstall skipifsilent unchecked

[Code]
const
  UserEnvironment = 'Environment';
  UserRunKey = 'Software\Microsoft\Windows\CurrentVersion\Run';
  WebView2Download = 'https://developer.microsoft.com/microsoft-edge/webview2/';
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
      RaiseException(CustomMessage('PathFailed'));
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

procedure InitializeWizard();
var
  ErrorCode: Integer;
begin
  if WizardSilent() or HasWebView2(HKLM32) or HasWebView2(HKCU) then
    Exit;
  if SuppressibleTaskDialogMsgBox(
    CustomMessage('WebViewTitle'), CustomMessage('WebViewBody'), mbInformation,
    MB_YESNO, [CustomMessage('WebViewYes'), CustomMessage('WebViewNo')], 0, IDNO) = IDYES then
    if not ShellExec('open', WebView2Download, '', '', SW_SHOWNORMAL, ewNoWait, ErrorCode) then
      MsgBox(FmtMessage(CustomMessage('OpenDownloadFailed'), [WebView2Download]), mbInformation, MB_OK);
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if (CurStep = ssPostInstall) and WizardIsTaskSelected('userpath') then
    UpdateUserPath(True);
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  DataDir: String;
begin
  if CurUninstallStep = usUninstall then
  begin
    UpdateUserPath(False);
    if RegValueExists(HKCU, UserRunKey, 'Orch') then
      if not RegDeleteValue(HKCU, UserRunKey, 'Orch') then
        Log('无法移除 Orch 的开机启动项。');
  end;
  if (CurUninstallStep <> usPostUninstall) or UninstallSilent() then
    Exit;

  DataDir := ExpandConstant('{localappdata}\orch');
  if not DirExists(DataDir) then
    Exit;
  { The first choice gets focus. Keep data unless the second choice is clicked. }
  if SuppressibleTaskDialogMsgBox(
    CustomMessage('UninstallTitle'),
    FmtMessage(CustomMessage('UninstallBody'), ['%LOCALAPPDATA%\orch']), mbConfirmation,
    MB_YESNO, [CustomMessage('UninstallKeep'), CustomMessage('UninstallClean')], 0, IDYES) = IDNO then
    if not DelTree(DataDir, True, True, True) then
      MsgBox(FmtMessage(CustomMessage('CleanFailed'), [DataDir]), mbInformation, MB_OK);
end;
