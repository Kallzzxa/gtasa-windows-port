# Builds the native 32-bit Windows port (gtasa.exe) using MSYS2 MinGW32.
$ErrorActionPreference = "Stop"
$env:PATH = "C:\msys64\mingw32\bin;C:\msys64\usr\bin;" + $env:PATH
$root = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Push-Location $root
try {
    cmake -S port/windows -B build/windows -G Ninja -DCMAKE_C_COMPILER=gcc -DCMAKE_CXX_COMPILER=g++
    ninja -C build/windows
    Write-Host "Build complete: $root\build\windows\gtasa.exe"
} finally {
    Pop-Location
}
