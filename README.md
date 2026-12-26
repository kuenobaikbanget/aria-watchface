<p align="center">
  <img src="app/src/main/res/drawable-nodpi/preview_aria.webp" width="240" alt="Aria HUD Watch Face Preview" />
</p>

<h1 align="center">Aria HUD</h1>

<p align="center">
  Wear OS 5 watch face featuring <strong>Aria</strong> from <em>Zenless Zone Zero</em>. Yes, I check the time way too often now.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Wear%20OS-5%20%28API%2034%2B%29-0E7490?style=flat-square&labelColor=1E2438" alt="Wear OS 5" />
  <img src="https://img.shields.io/badge/WFF-v2%20Pure%20XML-BE185D?style=flat-square&labelColor=1E2438" alt="WFF v2" />
  <img src="https://img.shields.io/badge/APK-~178%20KB-0369A1?style=flat-square&labelColor=1E2438" alt="APK Size" />
</p>

---

## About

A lightweight Watch Face Format v2 watch face built for the Xiaomi Watch 2 Pro (46mm round AMOLED), featuring **Aria** from **Zenless Zone Zero** (*Angels of Delusion*).

I wanted a watch face that's actually practical day-to-day — readable telemetry, good battery life, clean AOD — while still letting me look at Aria every time I raise my wrist. The clock sits off to the left so nothing covers her face, and everything runs natively as pure Wear OS 5 XML with no gyro drain.

## Features

- **Stacked Dot-Matrix Clock (`ndot.ttf`)**: Left-aligned cyan hours and white minutes framed by HUD corner brackets, with automatic 12h/24h support (`[IS_24_HOUR_MODE]`).
- **Dual Layered Perimeter Gauges**:
  - **Left (Cyan Gradient)**: Live bottom-up battery meter (`#0084FF → #00F0FF → #A6FFFF`).
  - **Right (Magenta Gradient)**: Live bottom-up step goal meter (`#9E1FFF → #FF2A85 → #FF9BCE`).
  - Recessed dark-glass troughs, outer bezel hairlines, 0–100% scale ticks, soft neon bloom, and inner light-pipe highlights.
- **Custom Vector Icons**: 11 SVG-rendered icons for battery, steps, heart rate, and 7 dynamic day/night weather conditions.
- **Switchable HUD Chip (`hud_chip`)**: Dark-glass capsule below the clock with 5 modes:

  | Mode | Description | Redraw Rate |
  | --- | --- | --- |
  | **Weather** *(default)* | Live Wear OS 5 °C temperature with 7 dynamic day/night icons | 1/min (battery-friendly) |
  | **Seconds** | Live seconds with a subtle 1Hz pulsing magenta dot | 1/sec |
  | **Heart Rate** | Live BPM readout (`[HEART_RATE]`) | On update |
  | **AM / PM** | Clean monospace period indicator | On change |
  | **Hidden** | Hides the chip and pulls the lower bracket up for a cleaner view of Aria | 1/min |

- **Bottom Telemetry & Todoist Complication**:
  - Minimal typographic row (`86% // [slot] // 6.4K`) with battery and footprint icons.
  - Transparent customizable center **`ComplicationSlot`** (`SHORT_TEXT`, `RANGED_VALUE`, `GOAL_PROGRESS`, `MONOCHROMATIC_IMAGE`, `SMALL_IMAGE`, `EMPTY`) preferring **Todoist** (`DayProgressService` primary, `ShortcutService` secondary) with a built-in live Celsius weather fallback when left empty.
- **Pure OLED AOD & Safe Zones**:
  - No `<Gyro>` or tilt listeners to keep standby drain low.
  - Top safe zone (`y = 0..54`) keeps Wear OS status icons clear of the `THU // 24 DEC` date capsule, and Ambient mode drops the background to pure `#000000` OLED black with dimmed clock, date, and perimeter bars.

## Install

Grab the ready-to-install APK from [**Releases**](https://github.com/kuenobaikbanget/aria-watchface/releases) (or build from source below), then sideload via ADB:

1. On your watch, enable **Settings → System → About → Build number** (tap 7 times).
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
   - **Center Slot**: Prefers **Todoist** out of the box if installed, accepts any Wear OS complication, or falls back to built-in live Celsius weather when left empty.

## Build & Validate

Validate the WFF v2 XML and build using Android Studio's bundled JBR:

```bash
python3 scripts/validate-wff.py
JAVA_HOME=/opt/android-studio/jbr ./gradlew clean assembleDebug
```

Output APK:

```text
app/build/outputs/apk/debug/app-debug.apk
```

---

<p align="center">
  <sub>Fan-made watch face featuring <strong>Aria</strong> from <em>Zenless Zone Zero</em> (HoYoverse). Non-commercial.</sub>
</p>
