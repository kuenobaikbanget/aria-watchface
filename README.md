# aria-watchface

Standalone pure-XML **Watch Face Format v2 (Wear OS 5)** watch face targeting **Xiaomi Watch 2 Pro** (46mm round AMOLED 466×466, Wear OS 5), blending Nothing OS dot-matrix minimalism with an edge-to-edge full-bleed portrait canvas and battery-friendly static rendering.

## Highlights

- **Pure WFF v2 (`hasCode="false"`)**: Zero Kotlin/Java runtime bytecode — rendered natively by Wear OS 5.
- **Custom 5×7 Circular Dot-Matrix Font (`res/font/ndot.ttf`)**: Tabular circular dot-matrix digits (`0`–`9` + `:`) with full 12h/24h support (`[IS_24_HOUR_MODE]`) and subtle 1Hz colon pulse in Interactive mode (steady in AOD).
- **Pure Typographic Bottom UI (Zero Chips / Zero Boxes)**:
  - Dead-centered Swiss/Nothing typographic readout (`[icon] 86% / [icon] 2/5 / [icon] 6.4K`) with tiny crisp geometric icons (battery, complication glyph, staircase steps), accent slashes and strong drop shadows over a clean subtle lower scrim.
  - Transparent customizable center **`ComplicationSlot`** (`slotId="1"`, `SHORT_TEXT` / `RANGED_VALUE` / `GOAL_PROGRESS` / `MONOCHROMATIC_IMAGE` / `SMALL_IMAGE` / `EMPTY`) with a dedicated **Todoist** handler: `DayProgressService` (SHORT_TEXT) as primary provider, `ShortcutService` (MONOCHROMATIC_IMAGE) as secondary, and a live WFF v2 weather temperature fallback (`[ic_weather] 28°C`) when left `EMPTY`.
  - Razor-thin `140×4` dynamic battery progress bar centered below the readout.
- **Battery-Friendly Static Rendering (Zero Gyro / Accelerometer Overhead)**:
  - No `<Gyro>` parallax or accelerometer tilt-shimmer listeners — eliminates continuous wrist-tilt sensor wakeups for maximum AMOLED battery life.
- **Three On-Watch Style Presets (`style_preset`)**:
  - **Acid Pop** (default): Vibrant portrait, Acid Lime (`#E7FF5B`) hours, slashes & battery bar, Hot Pink (`#FF4F8B`) colon & date dot.
  - **Nothing Mono**: Low-saturation industrial monochrome portrait, White (`#FFFFFF`) digits & battery bar, Nothing Red (`#D71921`) colon, date dot & slashes.
  - **Cyber Telemetry**: Midnight neon-indigo portrait, cyber HUD date capsule (`THU // 24 DEC`), asymmetric left-stacked `ndot` clock framed by HUD corner brackets, dual bottom-up live perimeter arcs (left Cyan `#00F0FF` battery gauge, right Magenta `#FF2A85` step goal gauge), and a proportional switchable **HUD Chip** (`hud_chip`: Seconds / Weather with 7 dynamic condition icons / Heart Rate / AM-PM / Hidden).
- **Wear OS 5 Safe Zones & Seamless AOD**:
  - Top clearance (`y = 0..54`) keeps Wear OS status icons clear of the date and clock.
  - Identical top header coordinates in Active and Ambient modes, pure `#000000` OLED ambient background, and dimmed pure-typographic `86% / 6420` bottom readout (`alpha="140"`).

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

1. Long-press the current watch face on Xiaomi Watch 2 Pro and select **Idol Dot Matrix** (or scroll to **Add more**).
2. Tap **Customize**:
   - **Style**: Switch between **Acid Pop**, **Nothing Mono**, and **Cyber Telemetry**.
   - **HUD Chip** *(Cyber Telemetry)*: Switch the proportional chip below the clock between **Seconds**, **Weather**, **Heart Rate**, **AM / PM**, or **Hidden**.
   - **Center Slot**: Todoist is the preferred provider out of the box (day progress + shortcut icon). Assign any other Wear OS complication (Weather, Calendar, Timer, Notifications, Heart Rate, etc.), or leave it empty to show built-in live Wear OS 5 Weather.
