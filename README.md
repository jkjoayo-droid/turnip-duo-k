# Turnip Duo K

Turnip (Mesa Vulkan) driver builds for the **Retroid Pocket Duo** (Adreno 722), tested with
The Legend of Zelda: Breath of the Wild on Peanuts Native.

This is [Voltagia/turnip-adreno722-duo](https://github.com/Voltagia/turnip-adreno722-duo) 7.46.1
(commit `8d1551f67a116105b9e315a2cb1869a157f3b4c5`) with one extra patch:

- `patches/95-k-pass-boundary-flush.py` — a full colour/depth cache clean and invalidate at every
  flush point outside a render pass. It removes the BOTW water / terrain corruption at the screen
  edges on the Adreno 722. Enabled at build time with `K_PASSFLUSH=1`.

## Download

Get `K7.1-7.zip` from [Releases](https://github.com/jkjoayo-droid/turnip-duo-k/releases) and pick it
in the emulator's GPU driver menu without unzipping it. What changed against Turnip Duo 5.1 is in
[release_notes/K7.1-7.md](release_notes/K7.1-7.md).

## Build

```
K_PASSFLUSH=1 MESA_REF=74920caaa0bed55313e7af00036c61515621913b BUILD_VARIANTS=cool-vz-lrz bash turnip_builder.sh
```

Needs the Android NDK (r29 was used). Everything else is described in
[UPSTREAM_README.md](UPSTREAM_README.md), the original README of the repository this is based on.

## Credits

Mesa and its Turnip / freedreno developers, Voltagia, okkyun7-cmd, vauzi (Vauzi-17/710),
sherft2607, ARMSX2, Turnip-Z and WN-Turnip. Mesa is under the MIT license. The patches keep
their authors' licenses.

An unofficial, experimental build. Report problems here, not to Mesa or the patch authors.
