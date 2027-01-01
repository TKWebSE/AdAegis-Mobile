"""Interact with the installed trial on a fresh CI emulator only."""
import calendar
import re
import subprocess
import time
import xml.etree.ElementTree as ET


def adb(*args):
    return subprocess.check_output(["adb", *args], timeout=30)


def find(label, shot, capture=None):
    for _ in range(12):
        time.sleep(1)
        try:
            result = adb("shell", "uiautomator", "dump", "/sdcard/adaegis.xml")
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            continue
        if b"dumped" not in result:
            continue
        xml = adb("exec-out", "cat", "/sdcard/adaegis.xml")
        with open(shot, "wb") as output:
            output.write(adb("exec-out", "screencap", "-p"))
        if not xml.startswith(b"<?xml"):
            continue
        root = ET.fromstring(xml)
        print("UI", [n.get("text", "")[:24] for n in root.iter("node") if n.get("text")][:24])
        # The stock launcher can stall during first boot on a busy CI host.
        # Only dismiss the two stock launcher dialogs, never an app ANR.
        if any(n.get("text") in ("Pixel Launcher isn't responding", "Quickstep isn't responding") for n in root.iter("node")):
            dismiss = next(n for n in root.iter("node") if n.get("text") == "Close app")
            tap(list(map(int, re.findall(r"\d+", dismiss.get("bounds")))))
            continue
        if capture is not None:
            capture[:] = [" ".join(n.get("text", "").split()) for n in root.iter("node")]
        for node in root.iter("node"):
            if " ".join(node.get("text", "").split()) == label:
                bounds = list(map(int, re.findall(r"\d+", node.get("bounds"))))
                if (bounds[2] > bounds[0] and bounds[3] > bounds[1]):
                    return bounds
    raise RuntimeError("Expected adaegis control not visible: " + label)


def tap(bounds):
    x, y, right, bottom = bounds
    adb("shell", "input", "tap", str((x+right)//2), str((y+bottom)//2))


time.sleep(6)
find("模擬判定 OFF", "home.png")
tap(find("模擬判定を有効にする", "home.png"))
find("模擬遮断 2 / 4", "active.png")
find("許可 notads.example", "active.png")
tap(find("例外許可 safe.ads.example", "active.png"))
find("模擬遮断 1 / 4", "except.png")
find("許可 safe.ads.example", "except.png")
tap(find("手動指定 video.example", "except.png"))
find("模擬遮断 2 / 4", "manual.png")
find("遮断 video.example", "manual.png")
package = "io.github.tkwebse.adaegis.trial"
adb("shell", "am", "force-stop", package)
adb("shell", "am", "start", "-W", "-n", package + "/.MainActivity")
find("模擬判定 OFF", "restored.png")
