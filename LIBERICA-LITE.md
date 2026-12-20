# Liberica Java 25 Lite Android — Alpha 1

Experimental source-compiled ARM64 Android/Bionic runtime for Minecraft Java 26.3 and MJLauncher. Based on BellSoft Liberica 25.0.5.1+5 source, with the existing pinned MojoLauncher Android cross-build scripts and an independently verified Linux AMD64 Liberica Lite boot JDK. The Linux binaries are host build tools only, never installed on Android.

- Preserves the existing Android JRE module list, native stripping, font overrides and HotSpot features.
- Changes jlink compression from 0 to zip-6. This is a custom Lite-style runtime, not an exact copy of the vendor's Lite distribution.
- No new garbage collector defaults, memory limits, CPU tuning or Java module removals.
- Uses strict Android patch preflight. Unknown source divergence fails the build; rejected patches are not ignored.
- Outputs `java25-liberica-lite-android-arm64.tar.xz`, SHA-256, release metadata, archive listing and installed module size.
- Import the inner tar.xz as a separate Java runtime. Keep the known-good Adoptium runtime as fallback. Compare identical Minecraft settings and heap size. Smaller module image is not proof of lower RAM usage or faster boot; decompression could increase CPU cost.

Unofficial experimental Android port. Build, import and gameplay must be verified. Existing Adoptium workflow and main branch are unchanged.
