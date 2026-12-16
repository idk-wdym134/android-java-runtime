# Android Java Runtime

Experimental Android ARM64 Java 25 runtime for MJLauncher / MojoLauncher.

## Target

- Android ARM64 (AArch64, Bionic), NDK r28c / API 21
- OpenJDK 25 HotSpot Server VM, release build
- Standalone `.tar.xz` archive for the launcher's custom runtime importer
- Intended for Minecraft 26.3; MobileGL compatibility must be tested on-device

## Build

Open **Actions → Android Java 25 ARM64 → Run workflow**. Select `source` to compile, `repack` to package the upstream rolling binary, or `both` for both. A change to the workflow or validation script also starts both jobs.

The source build uses Azul Zulu 25 as the Linux host boot JDK. The Android target is cross-compiled from upstream OpenJDK jdk25u with MojoLauncher Android patches. **It is not an official Azul Zulu Android distribution and is not branded as one.** The default source revision is pinned; the workflow can accept another full commit SHA if patch compatibility needs adjustment.

The repack job combines the official MojoLauncher Java 25 rolling release's universal and ARM64 archives into one importable runtime. This is an older baseline published on 2025-12-29, not a fresh Java security update and not Zulu.

## Install

Download the desired Actions artifact, extract its outer ZIP, then import the inner `.tar.xz` in MJLauncher under Java runtime management. Do not extract the inner archive. Select the imported runtime for the desired Minecraft instance.

- Source build: `openjdk-25-android-arm64.tar.xz`
- Repacked baseline: `mojo-jre25-arm64-repacked.tar.xz`

The archive has `release`, `bin/java`, `lib/modules`, and `lib/server/libjvm.so` at its root. Validation checks Java major version, AArch64 ELF architecture, Android dynamic linker and Bionic linkage, and archive integrity. Checksums and provenance accompany the output. Android gameplay, rendering and stability require device testing.

## Upstream and licensing

- [MojoLauncher Android OpenJDK build scripts](https://github.com/MojoLauncher/android-openjdk-build-multiarch/tree/0e50fe0272c635c8ac49f71903038e7c2936b923)
- [OpenJDK 25 update source](https://github.com/openjdk/jdk25u)
- [MojoLauncher rolling runtime release](https://github.com/MojoLauncher/android-openjdk-build-multiarch/releases/tag/rolling)
- [Azul Zulu host JDK](https://www.azul.com/downloads/)

The workflow checks out the upstream scripts rather than copying their source into this repository. Retain upstream runtime legal notices and review all applicable licenses before redistributing binaries. No public release is created by the workflow.
