
#define MyAppName "AttendAI"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "AttendAI"
#define MyAppExeName "AttendAI.exe"

[Setup]
SetupIconFile=AttendAI_Icon.ico
AppId={{A7D91F30-5C42-4D68-9E11-8A7DDA100001}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\AttendAI
DefaultGroupName={#MyAppName}
UninstallDisplayIcon={app}\{#MyAppExeName}
OutputDir=installer
OutputBaseFilename=AttendAI_Setup
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: unchecked

[Files]
Source: "dist\AttendAI\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\AttendAI"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\AttendAI"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch AttendAI"; Flags: postinstall nowait skipifsilent
