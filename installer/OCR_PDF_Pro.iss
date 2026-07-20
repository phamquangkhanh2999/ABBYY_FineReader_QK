[Setup]
AppName=OCR PDF Pro
AppVersion=1.0.0
AppPublisher=QK Soft
DefaultDirName={autopf}\OCR PDF Pro
DefaultGroupName=OCR PDF Pro
UninstallDisplayIcon={app}\OCR_PDF_Pro.exe
Compression=lzma2
SolidCompression=yes
OutputDir=..\dist
OutputBaseFilename=OCR_PDF_Pro_Setup
SetupIconFile=..\resources\icon.ico

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "..\build\dist\OCR_PDF_Pro\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\OCR PDF Pro"; Filename: "{app}\OCR_PDF_Pro.exe"
Name: "{autodesktop}\OCR PDF Pro"; Filename: "{app}\OCR_PDF_Pro.exe"; Tasks: desktopicon

[Code]
procedure InitializeUninstallProgressForm();
begin
  // Tùy chọn hỏi người dùng có muốn giữ lại AppData không
  if MsgBox('Do you want to keep your settings and workspaces in AppData?', mbConfirmation, MB_YESNO) = idNo then
  begin
    // Xóa AppData nếu người dùng chọn NO
    DelTree(ExpandConstant('{userappdata}\OCR PDF Pro'), True, True, True);
  end;
end;
