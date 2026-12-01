# Anomia OS — iOS 16.5 for the Galaxy S21 FE (SM-G990E, Exynos 2100)

Anomia OS is a fork of **[Jesvi iOS](https://github.com/jesvi-eulah/Jesvi-iOS)** (which runs iOS
16.5 natively on Exynos 990 Galaxy phones) retargeted to the **Galaxy S21 FE (SM-G990E, codename
`r9s`, Exynos 2100)**. Upstream's engine, loader, userland and release tooling are kept intact;
this fork adds the **Exynos 2100 SoC layer** and the **r9s device profile**.

> **Status: `development` — skeleton, honestly labelled.** The device tree, bring-up facts and
> installer are NOT built yet: an SoC port is measured on a real phone, not declared. Every
> unmeasured value in this tree carries a `TODO-MEASURE` marker instead of a made-up fact.
> Start at **[docs/ANOMIA-OS.md](docs/ANOMIA-OS.md)**.

## What already exists upstream (and is reused as-is)

| Layer | State |
|---|---|
| XNU 8796.121.2 kernel + Exynos 990 drivers | upstream, working on 990 phones |
| UEFI loader, userland, sysimage, release tooling | upstream |
| **Exynos 2100 evidence** | `jimmycarles9991-glitch/s21xnu` boots XNU on the S21+ (same SoC): 8 cores, touch, lock screen, UFS read path, GLES on Mali-G78 via Panfrost |
| **Hosted-Exynos template** | OneiOS's Galaxy A56 port (Exynos, hosted next to One UI, nothing flashed) |

## What this fork adds (today)

- `devices/exynos2100/` — the SoC layer: `soc.conf`, `platform.conf`, `platform.json`
- `devices/exynos2100/r9s/` — the S21 FE device profile: `device.conf`, `target.conf`, `device.json`
- Registration in `devices/manifest.conf` (HakiOS manifest format)
- `tools/release/targets.py` — platform layer is now selectable (`ANOMIA_PLATFORM=devices/exynos2100`), default unchanged
- `docs/ANOMIA-OS.md` — the bring-up checklist, install flow for an unlocked bootloader, and the honest risk table

## Roadmap

1. **Facts** — run `docs/ANOMIA-OS.md` "Bring-up checklist" on a real r9s → fill every `TODO-MEASURE`
2. **Kernel bring-up** — port the s21xnu Exynos 2100 evidence (GIC/SMP/UFS/touch) into this tree's driver layer
3. **First light** — framebuffer + boot-args, then lock screen, `gpu=2d`-equivalent CPU rendering
4. **Graphics** — Panfrost GLES on Mali-G78 (S21+ precedent)
5. **Daily use** — Wi-Fi, audio, haptics, battery; modem last, if ever

## Licenses and credits

Upstream licenses are preserved untouched: `LICENSE`, `LICENSE.APSL`, `NOTICE`. Anomia OS adds
nothing proprietary; iOS system images are assembled from Apple's own public firmware downloads
by the upstream tooling, exactly as Jesvi iOS does. Credit for the working engine belongs to
jesvi-eulah and the HakiOS/ios-sweet lineage.
