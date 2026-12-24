#!/usr/bin/env python3
"""Lightweight Watch Face Format v2 (Wear OS 5) static validator for aria-watchface."""

import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES_DIR = ROOT / "app" / "src" / "main" / "res"
MANIFEST_PATH = ROOT / "app" / "src" / "main" / "AndroidManifest.xml"
INFO_PATH = RES_DIR / "xml" / "watch_face_info.xml"
STRINGS_PATH = RES_DIR / "values" / "strings.xml"
WFF_PATH = RES_DIR / "raw" / "watchface.xml"

VALID_SYSTEM_PROVIDERS = {
    "APP_SHORTCUT",
    "DATE",
    "DAY_OF_WEEK",
    "FAVORITE_CONTACT",
    "NEXT_EVENT",
    "STEP_COUNT",
    "SUNRISE_SUNSET",
    "TIME_AND_DATE",
    "UNREAD_NOTIFICATION_COUNT",
    "WATCH_BATTERY",
    "WORLD_CLOCK",
    "DAY_AND_DATE",
    "EMPTY",
    "HEART_RATE",
}

VALID_COMPLICATION_TYPES = {
    "SHORT_TEXT",
    "LONG_TEXT",
    "MONOCHROMATIC_IMAGE",
    "SMALL_IMAGE",
    "PHOTO_IMAGE",
    "RANGED_VALUE",
    "GOAL_PROGRESS",
    "WEIGHTED_ELEMENTS",
    "EMPTY",
}

FORBIDDEN_LORE_STRINGS = [
    "NEW ERIDU",
    "AOD-01",
    "ANGELS OF DELUSION",
    "ARIA",
]

SYSTEM_FONTS = {"SYNC_TO_DEVICE", "SANS_SERIF", "SERIF", "MONOSPACE"}


def collect_drawables() -> set[str]:
    names = set()
    for d in RES_DIR.glob("drawable*"):
        if d.is_dir():
            for f in d.iterdir():
                if f.is_file():
                    names.add(f.stem)
    return names


def collect_fonts() -> set[str]:
    names = set()
    font_dir = RES_DIR / "font"
    if font_dir.is_dir():
        for f in font_dir.iterdir():
            if f.is_file():
                names.add(f.stem)
    return names


def collect_strings() -> set[str]:
    tree = ET.parse(STRINGS_PATH)
    return {
        el.attrib["name"]
        for el in tree.getroot().findall("string")
        if "name" in el.attrib
    }


def validate() -> list[str]:
    errors: list[str] = []

    # 1. Check AndroidManifest.xml
    manifest = ET.parse(MANIFEST_PATH).getroot()
    ns_android = "{http://schemas.android.com/apk/res/android}"
    app = manifest.find("application")
    if app is None:
        errors.append("AndroidManifest.xml missing <application>")
    else:
        if app.attrib.get(f"{ns_android}hasCode") != "false":
            errors.append('AndroidManifest.xml <application> must set android:hasCode="false"')
        props = {
            p.attrib.get(f"{ns_android}name"): p.attrib.get(f"{ns_android}value")
            for p in app.findall("property")
        }
        if props.get("com.google.wear.watchface.format.version") != "2":
            errors.append("AndroidManifest.xml missing com.google.wear.watchface.format.version=2")

    # Ensure zero Java/Kotlin source code exists
    src_main = ROOT / "app" / "src" / "main"
    for ext in ("*.kt", "*.java"):
        found = list(src_main.rglob(ext))
        if found:
            errors.append(f"Pure WFF APK must not contain {ext}: {found}")

    # 2. Check watch_face_info.xml
    info = ET.parse(INFO_PATH).getroot()
    if info.tag != "WatchFaceInfo":
        errors.append("watch_face_info.xml root must be <WatchFaceInfo>")

    # 3. Parse watchface.xml
    raw_text = WFF_PATH.read_text(encoding="utf-8")
    tree = ET.parse(WFF_PATH)
    wf = tree.getroot()

    if wf.tag != "WatchFace":
        errors.append(f"Root element must be <WatchFace>, got <{wf.tag}>")
    if wf.attrib.get("width") != "450" or wf.attrib.get("height") != "450":
        errors.append(f"Expected width=450 height=450, got {wf.attrib}")
    if wf.attrib.get("clipShape") != "CIRCLE":
        errors.append(f"Expected clipShape=CIRCLE, got {wf.attrib.get('clipShape')}")

    drawables = collect_drawables()
    fonts = collect_fonts()
    strings = collect_strings()

    # 4. Validate UserConfigurations
    user_configs = wf.find("UserConfigurations")
    declared_list_configs: dict[str, set[str]] = {}
    if user_configs is not None:
        for lc in user_configs.findall("ListConfiguration"):
            cid = lc.attrib.get("id")
            if not cid:
                errors.append("<ListConfiguration> missing id")
                continue
            dname = lc.attrib.get("displayName", "")
            dname_clean = dname.removeprefix("@string/")
            if dname_clean not in strings:
                errors.append(f"ListConfiguration '{cid}' displayName '{dname}' missing from strings.xml")
            opt_ids = set()
            for opt in lc.findall("ListOption"):
                oid = opt.attrib.get("id")
                if oid:
                    opt_ids.add(oid)
                odn = opt.attrib.get("displayName", "").removeprefix("@string/")
                if odn and odn not in strings:
                    errors.append(f"ListOption '{oid}' displayName '{odn}' missing from strings.xml")
                oicon = opt.attrib.get("icon", "").removeprefix("@drawable/")
                if oicon and oicon not in drawables:
                    errors.append(f"ListOption '{oid}' icon '{oicon}' missing from res/drawable*")
            declared_list_configs[cid] = opt_ids
            if lc.attrib.get("defaultValue") not in opt_ids:
                errors.append(f"ListConfiguration '{cid}' defaultValue not in options {opt_ids}")

    # 5. Walk all Scene elements
    scene = wf.find("Scene")
    if scene is None:
        errors.append("Missing <Scene>")
    else:
        for el in scene.iter():
            tag = el.tag

            # No WFF v3/v4-only attributes on <Variant>
            if tag == "Variant":
                for forbidden in ("duration", "interpolation", "startOffset"):
                    if forbidden in el.attrib:
                        errors.append(f"WFF v2 forbids <Variant {forbidden}=...>")
                if el.attrib.get("mode") != "AMBIENT":
                    errors.append(f"<Variant> mode must be AMBIENT, got {el.attrib.get('mode')}")

            # Group requires name attribute in WFF v2 XSD
            if tag == "Group":
                if not el.attrib.get("name"):
                    errors.append("<Group> missing required 'name' attribute")

            # ListOption inside Scene must have exactly 1 child per WFF v2 XSD
            if tag == "ListConfiguration":
                cid = el.attrib.get("id")
                if cid not in declared_list_configs:
                    errors.append(f"Scene <ListConfiguration id='{cid}'> not declared in <UserConfigurations>")
                for opt in el.findall("ListOption"):
                    if len(list(opt)) != 1:
                        errors.append(
                            f"Scene <ListOption id='{opt.attrib.get('id')}'> must wrap children in a single element (got {len(list(opt))})"
                        )

            # Image resources
            if tag == "Image":
                res = el.attrib.get("resource", "")
                if not res.startswith("["):
                    clean = res.removeprefix("@drawable/")
                    if clean not in drawables:
                        errors.append(f"<Image resource='{res}'> not found in res/drawable*")

            # Fonts
            if tag == "Font":
                fam = el.attrib.get("family", "")
                if fam not in SYSTEM_FONTS and fam not in fonts:
                    errors.append(f"<Font family='{fam}'> not found in res/font/")

            # Booleans must be uppercase TRUE/FALSE in WFF v2 XSD
            for bool_attr in ("isCustomizable", "ellipsis", "isRoundEdge"):
                if bool_attr in el.attrib and el.attrib[bool_attr] not in ("TRUE", "FALSE"):
                    errors.append(f"<{tag} {bool_attr}='{el.attrib[bool_attr]}'> must be TRUE or FALSE")

            # ComplicationSlot checks
            if tag == "ComplicationSlot":
                stypes = el.attrib.get("supportedTypes", "").split()
                for st in stypes:
                    if st not in VALID_COMPLICATION_TYPES:
                        errors.append(f"Invalid ComplicationSlot supportedType '{st}'")
                dpp = el.find("DefaultProviderPolicy")
                if dpp is not None:
                    prov = dpp.attrib.get("defaultSystemProvider", "")
                    ptype = dpp.attrib.get("defaultSystemProviderType", "")
                    if prov not in VALID_SYSTEM_PROVIDERS:
                        errors.append(f"Invalid defaultSystemProvider '{prov}'")
                    if ptype not in VALID_COMPLICATION_TYPES:
                        errors.append(f"Invalid defaultSystemProviderType '{ptype}'")
                    if ptype not in stypes:
                        errors.append(
                            f"defaultSystemProviderType '{ptype}' must be included in supportedTypes '{stypes}'"
                        )

            # RoundRectangle must have Fill or Stroke (not both inside one element)
            if tag == "RoundRectangle":
                has_fill = el.find("Fill") is not None
                has_stroke = el.find("Stroke") is not None
                if has_fill == has_stroke:
                    errors.append("<RoundRectangle> should contain either <Fill> or <Stroke>")

    # 6. Check for forbidden lore strings in watchface.xml and strings.xml (ignoring XML comments)
    for label, path in [("watchface.xml", WFF_PATH), ("strings.xml", STRINGS_PATH)]:
        text = path.read_text(encoding="utf-8")
        no_comments = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
        upper_text = no_comments.upper()
        for word in FORBIDDEN_LORE_STRINGS:
            if re.search(rf"(?<![A-Z0-9]){re.escape(word)}(?![A-Z0-9])", upper_text):
                errors.append(f"Forbidden lore string '{word}' found in {label}")

    return errors


def main() -> int:
    errs = validate()
    if errs:
        print("WFF v2 VALIDATION FAILED:")
        for e in errs:
            print(f"  - {e}")
        return 1
    print("WFF v2 VALIDATION PASSED:")
    print(f"  - watchface.xml: {WFF_PATH}")
    print(f"  - drawables: {sorted(collect_drawables())}")
    print(f"  - fonts: {sorted(collect_fonts())}")
    print(f"  - strings: {sorted(collect_strings())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
