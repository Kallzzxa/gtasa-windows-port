# Prepares a gamedata directory from your own copy of GTA: San Andreas Android v2.10 (APK + OBBs).
# Usage:
#   .\port\windows\setup-data.ps1 -Apk path\to\gtasa-v2.10.apk -MainObb path\to\main.8.com.rockstargames.gtasa.obb -PatchObb path\to\patch.8.com.rockstargames.gtasa.obb [-OutDir gamedata]
param(
    [Parameter(Mandatory=$true)][string]$Apk,
    [Parameter(Mandatory=$true)][string]$MainObb,
    [Parameter(Mandatory=$true)][string]$PatchObb,
    [string]$OutDir = "gamedata"
)

$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

Add-Type -AssemblyName System.IO.Compression.FileSystem
$zip = [System.IO.Compression.ZipFile]::OpenRead((Resolve-Path $Apk))
try {
    foreach ($entry in $zip.Entries) {
        if ($entry.FullName -like "assets/*" -and -not $entry.FullName.EndsWith("/")) {
            $dest = Join-Path $OutDir $entry.FullName
            $dir = Split-Path -Parent $dest
            if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
            [System.IO.Compression.ZipFileExtensions]::ExtractToFile($entry, $dest, $true)
        }
    }
} finally {
    $zip.Dispose()
}

Copy-Item -Force (Resolve-Path $MainObb) (Join-Path $OutDir "main.obb")
Copy-Item -Force (Resolve-Path $PatchObb) (Join-Path $OutDir "patch.obb")

Write-Host "$OutDir is ready! Run gtasa.exe with GTASA_DATA=$OutDir (or place gtasa.exe next to $OutDir)."
