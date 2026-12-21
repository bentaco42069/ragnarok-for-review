# What's been done on RAGNARÖK

RAGNARÖK is Cole's own Norse-themed handheld gaming OS for RK3562 devices (RG43V, RG43H and RG52-Mini). This page is the short version. The detail is in `RAGNAROK-OS-DEV-HANDOFF.md` (September 2026) and `memory/RAGNAROK-OS/`.

## Built by September 2026

From the handoff document:

- EmulationStation and RetroArch joined into one system that shares settings, theme and hotkeys
- Norse theme, boot splash and menus in Norse and English
- About 40 patch scripts for the front end: menus, battery and Wi-Fi status, scraper, fonts, translations
- Device tuning: CPU and GPU overclock, memory retuning, and a charging fix in the bootloader
- On-device calibrator, netplay on by default, an Archive.org downloader and a game card formatter

## Saved in the OS build since 24 November 2026

These are the build's own commit messages, tidied up, newest first. They say what was changed. They are not proof that each item was tested on a device.

| Commit | Change |
|---|---|
| `6f0bd67` | Memory overclock now starts from the untouched stock image. Charge-while-hosting added to RG43V v1 |
| `0c44220` | Fixed a bug in the memory overclock that could brick a device. Fixed Norse letters in front-end labels |
| `b0d42e3` | Boots into games instead of Kodi |
| `babb8aa` | Per-device emulator document regenerated |
| `0638543` | First-boot setup screen shows only once. HDMI audio error spam stopped. Offline Update and Oðins Blessanir naming |
| `0d20a2c` | Tools menu named Tól (Tools) |
| `bd9a4fc` | Valhagreat is the default font. Stormning font added. New splash |
| `f03b00d` | Performance Manager uses the real limits (CPU 2496, GPU 1100). Valkyries and Jomsborg moved into it |
| `38a22a5` | Slider fix, A/B buttons corrected, Wi-Fi on by default, new hostname, menu backgrounds fitted |
| `7b56edc` | Carousel pop-forward effect with the boot splash behind it |
| `c718548` | ARTFLIX box-art theme added as the default |
| `ef23cbd` | Boot guard scripts load the right profile file |
| `eac514d` | Per-device emulator document regenerated for the ARTFLIX build |
| `b805abd` | Boot progress drawn on the logo in the Valhagreat font |
| `974f8a4` | Boot splash text drawing links correctly |
| `2652311` | Old project name removed from the system. Splash moved into the system image. Netplay LAN connect |
| `cd462d0` | Netplay on by default. Subtitle mode. Game card formatter and Archive.org downloader in Tools |
| `63fd46e` | Baseline: the whole working build saved on 24 November |

## Still open

- **One image for every device.** Each image is locked to one device. Stock images detect the device at boot and load the right settings. The handoff calls this the main unfinished item (section 4a).
- **Handoff section 2 is out of date.** It says 838 changes were never saved. The build was saved on 24 November (`63fd46e`), and the changes above came after.
