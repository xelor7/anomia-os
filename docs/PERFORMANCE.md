# Anomia OS — performance plan for the r9s port

_How the port gets tuned, not just booted. Every item is applied only after its `TODO-MEASURE`
fact exists — tuning an unmeasured platform is how ports break phones._

## Bring-up order (from the evidence)

1. **SMP first** — s21xnu's proven series for this SoC: GIC redistributor stride fix
   (patch 0107), low-memory `CPU_ON` trampoline (0108), `cpus=8`. XNU treats cores as equal
   initially; the cluster asymmetry (1×X1 + 3×A78 + 4×A55) is tuned later, not at bring-up.
2. **UFS** — s21xnu's Exynos UFS host + link startup (2 lanes) landed before any root strategy;
   HS-G4 gear change stays behind a boot-arg until measured.
3. **Touch** — bit-banged I2C pattern (`touch_ts=1`, S2DOS05 power rail) is the S21+-family
   proof; r9s controller identity comes from the on-phone checklist before it is trusted.
4. **GPU** — `gpu=2d` first (A56 pattern). The GLES step rides the s21xnu/Panfrost Mali-G78
   evidence; Metal-on-Mali is upstream's own frontier (their G77 driver) — not day one.

## Tuning layers (in this tree)

| File | Layer | Status |
|---|---|---|
| `devices/exynos2100/r9s/tune/bootargs-performance.txt` | XNU boot-args merged at release build | skeleton, `TODO-MEASURE` markers |
| `docs/ANOMIA-OS.md` §2 | measured facts that unlock each tune | checklist ready |

## The companion stack (this fork's sibling repo)

The phone-side tuning story lives in **xelor7/anomia-kernel**: `anomia-tune` (zram/VM/IO/BBR,
works today) + `kitchen/` (full custom kernel with `CONFIG_HZ_1000`, preempt, kyber, BBR,
KernelSU built-in). The native iOS port and the custom kernel share one rule: measure, then tune.
