<p align="center">
  <img src="app/src/main/res/drawable-nodpi/preview_aria.webp" width="240" alt="Aria HUD Watch Face Preview" />
</p>

<h1 align="center">Aria HUD</h1>

<p align="center">
  Lightweight pure-XML <strong>Watch Face Format v2</strong> watch face for <strong>Wear OS 5</strong> (built for Xiaomi Watch 2 Pro, 46mm round AMOLED).
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Wear%20OS-5%20%28API%2034%2B%29-00F0FF?style=flat-square&labelColor=0A0C1A" alt="Wear OS 5" />
  <img src="https://img.shields.io/badge/WFF-v2%20Pure%20XML-FF2A85?style=flat-square&labelColor=0A0C1A" alt="WFF v2" />
  <img src="https://img.shields.io/badge/Code-Zero%20Kotlin%2FJava-A6FFFF?style=flat-square&labelColor=0A0C1A" alt="Zero Code" />
  <img src="https://img.shields.io/badge/APK-~178%20KB-00F0FF?style=flat-square&labelColor=0A0C1A" alt="APK Size" />
</p>

---

## Overview

**Aria HUD** pairs a midnight neon portrait of Aria with an asymmetric cyber telemetry dot-matrix HUD, layered gradient perimeter gauges, crisp vector icons, and battery-friendly static rendering (`hasCode="false"`, zero gyro/accelerometer wakeups).

### Features

- **Pure Watch Face Format v2 (`hasCode="false"`)**: Rendered natively by Wear OS 5 with compact WebP artwork (`~178 KB` APK).
- **Stacked Dot-Matrix Clock (`ndot.ttf`)**: Left-aligned cyan hours and white minutes framed by cyan/magenta HUD corner brackets, with automatic 12h/24h support (`[IS_24_HOUR_MODE]`).
- **Dual Layered Perimeter Gauges**:
  - **Left (Cyan Gradient)**: Live bottom-up battery meter (`#0084FF → #00F0FF → #A6FFFF`).
  - **Right (Magenta Gradient)**: Live bottom-up step goal meter (`#9E1FFF → #FF2A85 → #FF9BCE`).
  - Recessed dark-glass troughs, outer bezel hairlines, 0–100% scale ticks, soft neon bloom, and specular inner light-pipe highlights (all fade cleanly in AOD to a single dimmed OLED-safe bar).
- **Switchable HUD Chip (`hud_chip`)**: Dark-glass capsule below the clock with 5 modes:

  | Mode | Description | Redraw Rate |
  | --- | --- | --- |
  | **Weather** *(default)* | Live Wear OS 5 Celsius temperature with 7 dynamic day/night vector weather icons | 1/min (battery-friendly) |
  | **Seconds** | Live seconds readout with subtle 1Hz pulsing magenta indicator dot | 1/sec |
  | **Heart Rate** | Live BPM telemetry (`[HEART_RATE]`) | On update |
  | **AM / PM** | Clean monospace period indicator | On change |
  | **Hidden** | Collapses the chip and pulls the lower HUD bracket tight under the clock | 1/min |

- **Bottom Telemetry & Todoist Complication**:
  - Clean typographic readout (`86% // [slot] // 6.4K`) with crisp vector battery and footprint icons.
  - Customizable transparent center **`ComplicationSlot`** (`SHORT_TEXT`, `RANGED_VALUE`, `GOAL_PROGRESS`, `MONOCHROMATIC_IMAGE`, `SMALL_IMAGE`, `EMPTY`) preferring **Todoist** (`DayProgressService` primary, `ShortcutService` secondary) with a built-in live Celsius weather fallback when left empty.
- **Wear OS 5 Safe Zones & Pure OLED AOD**:
  - Top clearance (`y = 0..54`) keeps Wear OS status icons clear of the `THU // 24 DEC` date capsule.
  - Ambient mode drops the background and decorative chrome to pure `#000000` OLED black, keeping only the dimmed clock, date, minimal bottom telemetry, and dimmed perimeter bars.

## Install

Download the latest APK from [**Releases**](https://github.com/kuenobaikbanget/aria-watchface/releases) (or build from source below), then sideload via ADB:

1. On the watch, enable **Settings → System → About → Build number** (tap 7 times).
2. Enable **Developer options → ADB debugging** and **Wireless debugging**.
3. Connect and install:

```bash
adb connect <WATCH_IP>:<PORT>
adb install -r aria-hud-v1.0.0.apk
```

## Customize on the Watch

1. Long-press your current watch face and select **Aria HUD** (or scroll to **Add more**).
2. Tap **Customize**:
   - **HUD Chip**: Switch between **Weather** *(default)*, **Seconds**, **Heart Rate**, **AM / PM**, or **Hidden**.
   - **Center Slot**: Uses **Todoist** out of the box if installed, supports any Wear OS complication, or falls back to built-in live Celsius weather when left empty.

## Build & Validate

Run the WFF v2 static validator and build with Android Studio's bundled JBR:

```bash
python3 scripts/validate-wff.py
JAVA_HOME=/opt/android-studio/jbr ./gradlew clean assembleDebug
```

Output APK:

```text
app/build/outputs/apk/debug/app-debug.apk
```
