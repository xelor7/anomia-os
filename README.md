# Anomia OS

*Native iOS 16.5 upon the Galaxy S21 FE — SM-G990E, Exynos 2100, whose house-name is r9s.*

Anomia OS is a fork of [Jesvi iOS](https://github.com/jesvi-eulah/Jesvi-iOS), the work that
carries Apple's XNU kernel and the iOS 16.5 userland onto Samsung's Exynos hardware at real
speed — Metal upon Mali, LTE and VoLTE, cameras, touch, one hundred and twenty frames a
second. Upstream proved that craft upon the Exynos 990 and the S20 family. This fork turns the
same engine toward the Exynos 2100 and the S21 FE.

## The lineage

| Generation | Work | Whence |
|---|---|---|
| Aleph Security | 64-bit XNU upon QEMU | the proving ground |
| HakiOS (oosexgang) | iOS 16.5 userland upon Snapdragon, boot from RAM | the work made public |
| ios-sweet | the shim that stood in for iBoot | the shape of small ports |
| Jesvi iOS | Exynos 990, installed from TWRP, a daily driver | the parent of this fork |
| **Anomia OS** | **Exynos 2100, Galaxy S21 FE** | **this repository** |

## The state of the work, honestly told

| Piece | State |
|---|---|
| Upstream engine (XNU 8796.121.2, UEFI loader, userland, installer tooling) | upstream, proven on 990 phones |
| Exynos 2100 SoC layer (`devices/exynos2100/`) | skeleton in this fork; facts pending |
| r9s device profile (`devices/exynos2100/r9s/`) | registered; every unmeasured value marked `TODO-MEASURE` |
| Exynos 2100 evidence | the S21+ port boots XNU on this very chip: eight cores, touch, storage read, graphics proven |
| r9s kernel bring-up and installer | not yet; measurement comes first |

No installer is offered in this state, and none will be offered until the phone's own facts are
measured and written into the tree. This is the same law its parent projects keep: the firmware
is built from one's own copy of Apple's, and nothing unmeasured is ever flashed.

## What may be had, and what may not (yet)

- From the [releases](../../releases): the tree itself at each milestone, with notes.
- From the sibling repository [xelor7/anomia-kernel](https://github.com/xelor7/anomia-kernel):
  the tuning module and root module for the S21 FE — installable **today** on the stock
  firmware with Magisk — and the kitchen that builds the full custom kernel.
- A flashable Anomia OS image for the r9s: after the bring-up checklist in
  [docs/ANOMIA-OS.md](docs/ANOMIA-OS.md) has been run upon a real phone and its facts entered.

## The two roads

1. **Native** (this tree) — an unlocked bootloader, TWRP, and the built installer. The whole
   machine becomes iOS; a restore image returns it to One UI. Blocked on measurement and on the
   unlock toggle existing.
2. **Hosted** (sibling work) — a rooted phone, nothing flashed, iOS running beside One UI as a
   process upon its own kernel, after the manner of OneiOS. The fallback when the unlock is
   refused.

## Gather the facts, then build

[docs/ANOMIA-OS.md](docs/ANOMIA-OS.md) holds the bring-up checklist, the order of the build,
the install flow for an unlocked chain, and the risks written plainly. The tree's own audit
(`tools/anomia-audit.py`, run by CI upon every push) keeps the device layer honest.

## Credit and law

The working engine belongs to jesvi-eulah and the HakiOS and ios-sweet lineage that came
before; their licences (`LICENSE`, `LICENSE.APSL`, `NOTICE`) stand unaltered, and nothing of
Apple's is distributed here. The iOS system image is assembled from one's own copy of Apple's
publicly served firmware, by the upstream tooling, as upstream does.
