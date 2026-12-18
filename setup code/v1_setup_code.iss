
#define MyAppName "Expense Tracker"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Arben Bajrami"
#define MyAppExeName "Expense Tracker.exe"
#define SourceDir "Expense Tracker"

[Setup]
AppId={{A7F2C9D1-5B43-4E86-9A12-6D8F31B20547}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}

DefaultDirName={userdesktop}\{#MyAppName}
DefaultGroupName={#MyAppName}

DisableProgramGroupPage=yes
PrivilegesRequired=lowest

OutputDir=.
OutputBaseFilename=Expense_Tracker_Setup

Compression=lzma2
SolidCompression=yes
WizardStyle=modern

UninstallDisplayIcon={app}\{#MyAppExeName}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; \
    Description: "Create a desktop shortcut"; \
    GroupDescription: "Additional shortcuts:"; \
    Flags: unchecked
    
[Setup]
DefaultDirName={autopf}\Expense Tracker
PrivilegesRequired=admin

[Files]
Source: "{#SourceDir}\*"; \
    DestDir: "{app}"; \
    Excludes: "Expense_Tracker.db"; \
    Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#MyAppName}"; \
    Filename: "{app}\{#MyAppExeName}"

Name: "{userdesktop}\{#MyAppName}"; \
    Filename: "{app}\{#MyAppExeName}"; \
    Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; \
    Description: "Launch Expense Tracker"; \
    Flags: postinstall nowait skipifsilent