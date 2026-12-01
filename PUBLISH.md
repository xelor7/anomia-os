# anomia-os — publishing and release notes

This tree already lives at [xelor7/anomia-os](https://github.com/xelor7/anomia-os) as a public
fork of Jesvi-iOS. This file remains for whoever maintains the fork after thee.

## Keeping the fork current with upstream

```
git remote add upstream https://github.com/jesvi-eulah/Jesvi-iOS.git
git fetch upstream
git merge upstream/main          # resolve in favour of measured facts
git push
```

CI (`anomia-ci`) audits both device layers on every push; the audit passes only while every
claim in the tree is either measured or marked `TODO-MEASURE`.

## Cutting a release

1. Bump `VERSION` and update `RELEASE-NOTES.md`
2. `git tag vX.Y.Z-r9s && git push origin vX.Y.Z-r9s`
3. GitHub → Releases → publish the release for the tag, paste the notes

## What belongs in a release, and what never does

Belongs: the tree, the notes, checksums of any built artifact.
Never: Apple's firmware or its pieces, anyone's IMEI or EFS, unmeasured "facts", or links to
private drives. The parent projects' law is kept: nothing of Apple's is distributed here.
