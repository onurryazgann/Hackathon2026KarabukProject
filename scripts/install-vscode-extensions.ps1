# Run from PowerShell: powershell -ExecutionPolicy Bypass -File .\scripts\install-vscode-extensions.ps1
$ErrorActionPreference = "Continue"
if (-not (Get-Command code -ErrorAction SilentlyContinue)) {
  Write-Error "VS Code 'code' komutu bulunamadi. VS Code kurun ve komutu PATH'e ekleyin."
  exit 1
}
$extensions = @(
  "openai.chatgpt",
  "eamodio.gitlens",
  "esbenp.prettier-vscode",
  "dbaeumer.vscode-eslint",
  "usernamehw.errorlens",
  "ms-vsliveshare.vsliveshare",
  "rangav.vscode-thunder-client",
  "bradlc.vscode-tailwindcss",
  "ms-python.python",
  "ms-python.vscode-pylance",
  "github.vscode-pull-request-github"
)
$failed = @()
foreach ($extension in $extensions) {
  Write-Host "Kuruluyor: $extension"
  & code --install-extension $extension
  if ($LASTEXITCODE -ne 0) {
    $failed += $extension
    Write-Warning "Kurulamadi: $extension"
  }
}
if ($failed.Count -gt 0) {
  Write-Warning "Basarisiz eklentiler: $($failed -join ', ')"
  exit 1
}
Write-Host "Eklentiler yuklendi. VS Code'u acin ve Codex'e oturum acin."
