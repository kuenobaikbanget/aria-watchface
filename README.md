# aria-watchface

Standalone pure-XML **Watch Face Format v2 (Wear OS 5)** watch face targeting **Xiaomi Watch 2 Pro** (46mm round AMOLED 466×466, Wear OS 5), blending Nothing OS dot-matrix minimalism with an edge-to-edge full-bleed portrait canvas.

## Highlights

- **Pure WFF v2 (`hasCode="false"`)**: Zero Kotlin/Java runtime bytecode — rendered natively by Wear OS 5.
- **Custom 5×7 Circular Dot-Matrix Font (`res/font/ndot.ttf`)**: Tabular circular dot-matrix digits (`0`–`9` + `:`) with zero layout jitter and full 12h/24h support (`[IS_24_HOUR_MODE]`).
- **Two On-Watch Style Presets (`style_preset`)**:
  - **Acid Pop** (default): Full-color portrait, Acid Lime (`#E7FF5B`) hours, Hot Pink (`#FF4F8B`) colon & date dot, Acid Lime battery pill, Cyan (`#38BDF8`) complication pill.
  - **Nothing Mono**: Desaturated industrial monochrome portrait, White (`#FFFFFF`) digits, Nothing Red (`#D71921`) colon, date dot & complication pill accent.
- **Wear OS 5 Safe Zones & Seamless AOD**:
  - Top clearance (`y = 0..54`) keeps Wear OS status icons clear of the date and clock.
  - Identical top header coordinates in Active and Ambient modes for a smooth fade transition on wake, pure `#000000` OLED ambient background, and dimmed bottom battery + steps readout.
- **Customizable Right Pill Complication (`slotId="1"`)**: Supports `SHORT_TEXT`, `RANGED_VALUE`, and `EMPTY` (defaults to live WFF v2 `[WEATHER.TEMPERATURE]` when empty).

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
   - **Style**: Switch between **Acid Pop** and **Nothing Mono**.
   - **Right Pill**: Assign any Wear OS complication (Weather, Calendar, Timer, Notifications, Steps, etc.), or leave it empty to show built-in live Wear OS 5 Weather.
