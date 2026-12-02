# Windows Port

A native 32-bit (`i686`) Windows build of GTA: San Andreas Android v2.10:
- **Window / Input / Gamepad:** SDL2
- **Graphics:** OpenGL ES 2.0 via Google ANGLE (`libEGL.dll` + `libGLESv2.dll` -> Direct3D 11)
- **Audio:** OpenAL Soft (`OpenAL32.dll`)

You need your own copy of the Android v2.10 APK and OBB files (`gtasa-v2.10.apk`, `main.8.com.rockstargames.gtasa.obb`, `patch.8.com.rockstargames.gtasa.obb`).

## Preparing game data

```powershell
.\port\windows\setup-data.ps1 `
  -Apk "path\to\gtasa-v2.10.apk" `
  -MainObb "path\to\main.8.com.rockstargames.gtasa.obb" `
  -PatchObb "path\to\patch.8.com.rockstargames.gtasa.obb" `
  -OutDir "build\windows\gamedata"
```

## Running

```powershell
cd build\windows
.\gtasa.exe
```

Or point `GTASA_DATA` to any folder containing `assets/`, `main.obb`, and `patch.obb`:

```powershell
$env:GTASA_DATA = "D:\Games\gtasa-gamedata"
.\build\windows\gtasa.exe
```

Save files are stored in `%APPDATA%\gtasa\`.

## Rebuilding

```powershell
.\port\windows\build.ps1
```

## Controls

Keyboard & mouse use the game's built-in PC layout (`CHIDKeyboardPC`):
- **WASD:** Move
- **Mouse:** Look
- **Left Click:** Attack / Fire
- **Tab:** Enter / Exit vehicle
- **Space:** Jump
- **Shift:** Sprint
- **Gamepad (Xbox/XInput):** Takes over automatically on first button press
