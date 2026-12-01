# anomia-os v1.0.0-r9s — final release (skeleton milestone)

**First public release of the Anomia OS tree.**

This release is the complete fork skeleton of Jesvi-iOS retargeted to the Galaxy S21 FE
(SM-G990E, `r9s`, Exynos 2100). It is **not** a flashable ROM — it is the foundation the
bring-up work happens on, honestly labelled `development` with every unmeasured fact marked
`TODO-MEASURE`.

## In this release

- `devices/exynos2100/` — new SoC layer: `soc.conf`, `platform.conf`, `platform.json`
- `devices/ex2100/r9s/` — S21 FE device profile: `device.conf`, `target.conf`, `device.json`
- `tools/anomia-audit.py` + CI (`.github/workflows/anomia-ci.yml`) — device-layer audit on
  every push, both platforms
- `tools/release/targets.py` — platform-layer selector (`ANOMIA_PLATFORM`)
- `docs/ANOMIA-OS.md` — bring-up checklist, install flow, risks
- Upstream Jesvi-iOS engine untouched: XNU 8796.121.2, UEFI loader, userland, TWRP tooling

## What ships in the next milestone (v1.1)

- Measured r9s facts filling every `TODO-MEASURE` (run `docs/ANOMIA-OS.md` §2 on the phone)
- Exynos 2100 kernel bring-up patches ported from the s21xnu S21+ evidence (SMP → UFS → touch)
- First-light boot profile + preflight installer (`WRITES=false`)

## Requirements to build/flash (any future installer)

Unlocked bootloader (OEM unlocking present and on), TWRP 3.7.1+, macOS or GitHub CI build env.
See docs/ANOMIA-OS.md §3. Do NOT install anything built with unmeasured facts.
