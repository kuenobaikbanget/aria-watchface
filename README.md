<p align="center">
  <img src="app/src/main/res/drawable-nodpi/preview_aria.webp" width="240" alt="Aria HUD Watch Face Preview" />
</p>

<h1 align="center">Aria HUD</h1>

<p align="center">
  <em>"No, I didn't hand-write 700 lines of pure Wear OS 5 XML just to stare at Aria every time I check the time. Anyway, here's the APK."</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Wear%20OS-5%20%28API%2034%2B%29-0E7490?style=flat-square&labelColor=1E2438" alt="Wear OS 5" />
  <img src="https://img.shields.io/badge/WFF-v2%20Pure%20XML-BE185D?style=flat-square&labelColor=1E2438" alt="WFF v2" />
  <img src="https://img.shields.io/badge/Code-Zero%20Kotlin%2FJava-4F46E5?style=flat-square&labelColor=1E2438" alt="Zero Code" />
  <img src="https://img.shields.io/badge/APK-~178%20KB-0369A1?style=flat-square&labelColor=1E2438" alt="APK Size" />
  <img src="https://img.shields.io/badge/Character-Aria%20%28ZZZ%29-DB2777?style=flat-square&labelColor=1E2438" alt="Aria from Zenless Zone Zero" />
</p>

---

## Who's on the Dial?

That's **Aria** from **Zenless Zone Zero** (*Angels of Delusion*) — virtual idol, neon menace, and the sole reason my Xiaomi Watch 2 Pro screen-on time somehow doubled after installing this.

Look, I'm a completely normal, well-adjusted developer. I just happened to think: *what if checking the time, weather, and my step count also came with a full-bleed midnight-neon portrait of Aria framed by glowing telemetry arcs?* So I trimmed everything down to a razor-light **178 KB pure-XML Watch Face Format v2** build with zero bloat and maximum wrist-glancing uptime.

*(Lowkey down bad? Maybe. Highkey optimized for AMOLED battery life? Absolutely.)*

## Features

- **Pure Watch Face Format v2 (`hasCode="false"`)**: Zero Kotlin/Java runtime bytecode — rendered natively by Wear OS 5 with compact WebP artwork (`~178 KB` APK, down from `1.7 MB`).
- **Stacked Dot-Matrix Clock (`ndot.ttf`)**: Left-aligned cyan hours and white minutes framed by HUD corner brackets, neatly tucked to the side so nothing blocks Aria's face. Full 12h/24h support (`[IS_24_HOUR_MODE]`).
- **Dual Layered Perimeter Gauges**:
  - **Left (Cyan Gradient)**: Live bottom-up battery meter (`#0084FF → #00F0FF → #A6FFFF`).
  - **Right (Magenta Gradient)**: Live bottom-up step goal meter (`#9E1FFF → #FF2A85 → #FF9BCE`).
  - Built with recessed dark-glass troughs, outer bezel hairlines, 0–100% scale ticks, soft neon bloom, and specular inner light-pipe highlights.
- **Crisp Vector Icons**: All 11 icons (battery, footprints, heart rate, 7 dynamic day/night weather states + white fallback) are SVG-crafted so nothing looks MS-Paint-chopped next to her.
- **Switchable HUD Chip (`hud_chip`)**: Dark-glass capsule below the clock with 5 modes:

  | Mode | What it does | Redraw Rate |
  | --- | --- | --- |
  | **Weather** *(default)* | Live Wear OS 5 °C temperature with 7 dynamic day/night weather icons | 1/min (battery-friendly) |
  | **Seconds** | Live seconds with a 1Hz pulsing magenta dot (for counting down to the next banner) | 1/sec |
  | **Heart Rate** | Live BPM (`[HEART_RATE]`) — scientifically monitors spikes every time you raise your wrist | On update |
  | **AM / PM** | Clean monospace period indicator | On change |
  | **Hidden** | Collapses the chip and pulls the lower HUD bracket up for an even cleaner view of Aria | 1/min |

- **Bottom Telemetry & Todoist Complication**:
  - Clean typographic bottom row (`86% // [slot] // 6.4K`) with neon battery and footprint icons.
  - Transparent customizable center **`ComplicationSlot`** (`SHORT_TEXT`, `RANGED_VALUE`, `GOAL_PROGRESS`, `MONOCHROMATIC_IMAGE`, `SMALL_IMAGE`, `EMPTY`) preferring **Todoist** (`DayProgressService` primary, `ShortcutService` secondary) with a built-in live Celsius weather fallback when left empty.
- **Battery-Friendly Static Rendering & Pure OLED AOD**:
  - Zero `<Gyro>` or accelerometer listeners — not because I don't want parallax, but because the battery needs to last all day so I can keep checking the time for no reason.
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
  <sub>Fan-made watch face featuring <strong>Aria</strong> from <em>Zenless Zone Zero</em> (HoYoverse). Non-commercial, made purely out of affection and mild sleep deprivation.</sub>
</p>
