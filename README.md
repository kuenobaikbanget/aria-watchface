# Aria HUD (`aria-watchface`)

Standalone pure-XML **Watch Face Format v2 (Wear OS 5)** watch face targeting **Xiaomi Watch 2 Pro** (46mm round AMOLED 466×466, Wear OS 5), pairing a midnight neon portrait of Aria with a cyber telemetry dot-matrix HUD and lightweight static rendering.

## Highlights

- **Pure WFF v2 (`hasCode="false"`)**: Zero Kotlin/Java runtime bytecode — rendered natively by Wear OS 5 with compact WebP artwork.
- **Asymmetric Stacked Dot-Matrix Clock (`res/font/ndot.ttf`)**: Left-aligned cyan hours & white minutes framed by cyan/magenta HUD corner brackets, with full 12h/24h support (`[IS_24_HOUR_MODE]`).
- **Dual Bottom-Up Perimeter Arcs**: Left Cyan (`#00F0FF`) live battery gauge and right Magenta (`#FF2A85`) live step goal gauge, cleanly dimmed in AOD on pure `#000000` OLED black.
- **Switchable HUD Chip (`hud_chip`)**: Proportional dark-glass chip below the clock with 5 modes — **Weather** (default, battery-friendly 1/min redraw with 7 dynamic day/night condition icons in °C), **Seconds** (live 1Hz dot), **Heart Rate**, **AM / PM**, or **Hidden**.
- **Pure Typographic Bottom Telemetry & Todoist Complication**:
  - Clean bottom readout (`[icon] 86% // [slot] // [icon] 6.4K`) with cyan/magenta icons and double-slashes.
  - Transparent customizable center **`ComplicationSlot`** (`slotId="1"`, `SHORT_TEXT` / `RANGED_VALUE` / `GOAL_PROGRESS` / `MONOCHROMATIC_IMAGE` / `SMALL_IMAGE` / `EMPTY`) preferring **Todoist** (`DayProgressService` primary, `ShortcutService` secondary) with a built-in live Wear OS 5 Celsius weather fallback when left `EMPTY`.
- **Battery-Friendly Static Rendering**:
  - Zero `<Gyro>` or accelerometer tilt listeners.
  - Top clearance (`y = 0..54`) keeps Wear OS status icons clear of the `THU // 24 DEC` date capsule, and AOD drops the background to pure OLED black.

## Build & Validate

System default Java on some setups may be newer than Gradle supports; run Gradle with Android Studio's bundled JBR:

```bash
python3 scripts/validate-wff.py
JAVA_HOME=/opt/android-studio/jbr ./gradlew clean assembleDebug
```

Built debug APK output:

```text
app/build/outputs/apk/debug/app-debug.apk
```

## Install on Xiaomi Watch 2 Pro

1. On the watch, enable **Settings → System → About → Build number** (tap 7 times), then enable **Developer options → ADB debugging** and **Wireless debugging**.
2. Pair/connect via `adb` and install the APK:

```bash
adb connect <WATCH_IP>:<PORT>
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

## Customize on the Watch

1. Long-press the current watch face on Xiaomi Watch 2 Pro and select **Aria HUD** (or scroll to **Add more**).
2. Tap **Customize**:
   - **HUD Chip**: Switch the chip below the clock between **Weather** (default), **Seconds**, **Heart Rate**, **AM / PM**, or **Hidden**.
   - **Center Slot**: Todoist is the preferred provider out of the box (day progress + shortcut icon). Assign any other Wear OS complication (Weather, Calendar, Timer, Notifications, Heart Rate, etc.), or leave it empty to show built-in live Wear OS 5 Weather.
