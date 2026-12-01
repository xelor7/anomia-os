# anomia-os → your GitHub as a public fork (60 seconds)

## The fork route (gives you the real fork relationship)

1. Open https://github.com/jesvi-eulah/Jesvi-iOS → top-right **Fork** → Create fork
2. Your fork page → **Settings → General → Repository name** → rename to **`anomia-os`** → Rename
3. Download `anomia-os-r9s-kit.zip` (Drive s21 folder), unzip — it contains exactly this repo's
   Anomia files + `APPLY.txt` mapping each file to its destination folder
4. In your repo: **Add file → Upload files** → drag the files, following APPLY.txt paths
   (drag whole folders: `devices/exynos2100/...`, `docs/ANOMIA-OS.md`, `README.md`,
   `devices/manifest.conf`, `tools/release/targets.py`, `tools/anomia-audit.py`,
   `.github/workflows/anomia-ci.yml`, `RELEASE-NOTES.md`, `VERSION`)
   → Commit: `Anomia OS: Exynos 2100 layer + r9s (S21 FE) profile`

## The git route (exact tree, includes history)

```
unzip anomia-os-full.zip
cd anomia-os
git remote set-url origin https://github.com/YOURNAME/anomia-os.git
git push -u origin main
```
(login with your GitHub username + a Personal Access Token as the password)

## Final release (2 minutes)

Your repo → **Releases → Draft a new release** → tag `v1.0.0-r9s` (create on publish) →
title `anomia-os v1.0.0-r9s — skeleton milestone` → paste `RELEASE-NOTES.md` → **Publish** ✅
CI (anomia-ci) will run automatically on every push after step 4 and validate the device layer.

## Or hand me the keys

Create a GitHub Personal Access Token (Settings → Developer settings → Tokens → classic →
`repo` scope) and send it — I create both public repos (anomia-os fork + anomia-kernel), push
the trees, and publish both v1.0.0 releases myself.
