---
name: ragnarok-settings-deploy-via-gamecard
description: "How to move settings between his two RG43V handhelds — via the GAME CARD's .config, NOT over SSH/network. The .95 handheld's SSH is unreachable; don't rabbit-hole on it again."
metadata: 
  node_type: memory
  type: project
  originSessionId: d2bc4a71-19ba-4ab7-b95c-2597da401dd8
  modified: 2026-08-01T06:13:13.816Z
---

**To copy settings from one RG43V to the other RG43V, write them onto the GAME CARD in the PC — do NOT try to SSH into the target handheld.** (8/1 — I burned ~2 hours on SSH/SMB before he made me do the obvious thing.)

- His **game card** (exFAT, label `GameCard`, ~477GB, drive letter varies — was **E:**) is shared between both RG43V handhelds and **carries a full Ragnarok `.config` at its root** (`E:\.config\`) — retroarch.cfg, all ~1869 per-game/core override configs, `emulationstation/es_input.cfg` (controller maps), `es_settings.cfg`, drastic/duckstation/flycast, `emulationstation-ragnarok.bin`, `.ragnarok-setup-done`. **Settings live on the card**, exactly like he kept insisting. Saves live in `E:\savestates\<system>\<core>\*.state`; roms in `E:\<system>\`.
- **Deploy = extract the settings backup onto the card root:** `tar -xzf ragnarok-settings-*.tar.gz -C /e/` (Git Bash). It writes `E:\.config\...` additively — games untouched. Backup lives at `C:\Users\Benta\Ragnarok-Backups\ragnarok-settings-20260731-2304.tar.gz` (191MB, from .73). Then `sync` before eject.
- **The tar `exit 2` is EXPECTED and harmless** — it's only symlinks that point at internal OS paths (`/usr/lib/systemd/...`, theme/locale/es_features → `/usr/...`, gmu/hypseus links) which can't exist on an exFAT card and which the handheld already has internally. **None of the real settings files are symlinks** — retroarch.cfg / the 1869 `retroarch/config/*` / es_input.cfg all copy fine. Verify by size + `grep input_ retroarch.cfg`, don't panic at exit 2.
- **Do NOT waste time SSHing to the second handheld (.95 / hostname `[REMOVED]`, MAC 92-78-88-...).** It answers ping but **port 22 is dead** (no listening sshd) even in-game, even with the on-screen "SSH ON" toggle held — that OS's toggle doesn't produce a reachable sshd. Old archive creds `[REMOVED]`/`[REMOVED]` were for a prior ArkOS build; irrelevant now. `[REMOVED]` on the LAN is a PC (OpenSSH_9.8), not a handheld. Main handheld `[REMOVED]` (root/[REMOVED]) is the only one with working SSH. DHCP churns these IPs (.73/.95/.102 have bounced). See [[bentaco-which-card-is-which]], [[ragnarok-device-ssh]].
- **GameCard rule still holds:** additive only, never delete/overwrite his games — see [[bentaco-which-card-is-which]] (378GB of his games, NEVER TOUCH the game folders).
