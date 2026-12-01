# Anomia OS — master plan, bring-up checklist, and install flow

_Anomia OS = Jesvi iOS fork for the Galaxy S21 FE (SM-G990E, `r9s`, Exynos 2100). 2026-12-01._

## 0. Where the project really is

| Component | State |
|---|---|
| Upstream engine (XNU 8796.121.2, UEFI loader, userland, TWRP installer, restore ZIP) | upstream, validated on Exynos 990 phones |
| Exynos 2100 SoC layer (`devices/exynos2100/`) | skeleton in this fork, facts pending |
| r9s device profile (`devices/exynos2100/r9s/`) | registered, `TODO-MEASURE` markers everywhere |
| r9s kernel bring-up (GIC, SMP, UFS, touch, panel) | not started — the real work |
| r9s installer ZIP | blocked by bring-up + `installer_validated: false` |

**There is no anomia-os ZIP to flash yet, and this doc will not pretend otherwise.** What exists
today: the complete fork skeleton on your GitHub account + the evidence and template to do the
bring-up + the kernel-side root deliverable (see §4).

## 1. The evidence this port stands on

1. **Same SoC already boots XNU:** `jimmycarles9991-glitch/s21xnu` (Galaxy S21+, Exynos 2100):
   iOS 16 lock/home screen, 8-core SMP (`cpus=8`, GIC redistributor stride fix + low-memory
   CPU_ON trampoline), touch via bit-banged I2C (`touch_ts=1`), Exynos UFS read path, HFS+ root
   on UFS, and (iOSOnAnd tracker, 2026-11-26) GLES on Mali-G78 via Panfrost.
2. **Same app-family, Exynos hosted port:** OneiOS's Galaxy A56 (Exynos 1580) — iOS next to One
   UI, nothing flashed, lock screen + touch on a real phone. If the native boot fights back, this
   is the fallback route on the same phone.
3. **Upstream's own same-SoC porting guide:** `docs/porting/new-device.md` (this fork keeps it).

## 2. Bring-up checklist (run on the real phone, fill every TODO-MEASURE)

```sh
adb shell getprop ro.product.model ro.product.device ro.soc.model ro.hardware
adb shell getprop ro.soc.manufacturer ro.build.version.release
adb shell dumpsys SurfaceFlinger | grep -E "GLES|fps" | head
adb shell ls /dev/mali* ; adb shell getprop ro.hardware.egl
adb shell getprop | grep -E "touch|panel|vibrator|light" | head -20
adb shell su -c "cat /proc/partitions"   # PIT names (needs root)
adb shell su -c "ls -l /dev/block/by-name" 2>/dev/null
```

Then, in order:
1. Fill `devices/exynos2100/platform.conf` (boot-args, boot DTB from the stock `boot.img` via
   `tools/y2s/stock-info.py boot-trees`, GIC confirm)
2. Fill `devices/exynos2100/r9s/target.conf` + `device.json` (panel, touch, chips)
3. Port the s21xnu Exynos 2100 kernel patches into `xnu/` (one series at a time: SMP → UFS → touch)
4. `./build.sh release --dry-run --set TARGETS=r9s --set ANOMIA_PLATFORM=devices/exynos2100`
   (tooling needs the platform plumbing finished — `targets.py` reads it, build.sh wiring is next)
5. Preflight ZIP with `WRITES=false` → boot test → only then `installer_validated: true`

## 3. Install flow (once an installer exists — unlocked bootloader required)

1. Unlock BL: Settings → Developer options → **OEM unlocking** must exist and be ON; then
   Download Mode → follow the unlock prompt. **This wipes the phone.** If the toggle is missing
   on your firmware, no unlock exists — stop here.
2. Back up Boot / System / EFS in TWRP (EFS holds the IMEI) → copy to PC.
3. Build the installer per §2.5 (or take a validated release ZIP if one exists by then).
4. TWRP → Install → `anomia-os-fresh_r9s.zip` → reboot.
5. Back to Android: flash the Restore ZIP for r9s (wait for Vol-Down cancel window / Vol-Up confirm).
6. Never touch EFS, modem, bootloader, param, dtbo, vbmeta (`PLATFORM_PROTECTED_PARTITIONS`).

## 4. Root deliverable for the unlocked phone (already built)

- `kko-HZH4.ko` — KernelSU kernel module built for THIS phone's exact kernel
  (`5.4.242-32179049-abG990EXXSOHZH4`, vermagic-matched). Source and artifact live in the
  sibling repository `xelor7/anomia-kernel` (`prebuilt/kko-HZH4.ko`, release v1.0.0-HZH4).
- The sibling repo's Magisk module loads it at every boot (`post-fs-data.sh` runs `insmod`
  with `nokprobe=1 allow_shell=1 nopolicy=1 dpolicy_inject=1`); the KernelSU manager — taken
  from the official KernelSU project's releases page — then shows root.
- Flow after unlock: Odin-flash Magisk-patched AP (Magisk app → patch `AP_*.tar`) → install the
  sibling repo's module zip → root lives. TWRP route also works.

## 5. Risks, honestly

- Unlocking the bootloader on this firmware generation may be impossible (no OEM-unlock toggle on
  One UI 8 — §3 step 1 is the go/no-go for the whole native route). If it is impossible, the
  hosted OneiOS route in `../oneios-s21fe/` is the only route that does not need it.
- An SoC bring-up (2100) is months of measured work; upstream's validated daily-driver status is
  for 990 phones only.
- App Store / Apple ID / iMessage / FairPlay do not work on any route in this ecosystem.
- Every claim in this tree that is not measured is marked `TODO-MEASURE` — keep it that way.
