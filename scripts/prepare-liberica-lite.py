#!/usr/bin/env python3
"""Prepare known Android patch context and enable compressed jlink modules.
Fail closed if source or upstream script changes. No module removals or GC changes.
"""
from pathlib import Path
import sys

src, patch, image_script = map(Path, sys.argv[1:])
text = patch.read_text()
source = (src / "make/autoconf/libraries.m4").read_text()
old = """@@ -42,8 +42,8 @@ m4_include([lib-tests.m4])
 AC_DEFUN_ONCE([LIB_DETERMINE_DEPENDENCIES],
 [
   # Check if X11 is needed
-  if test "x$OPENJDK_TARGET_OS" = xwindows || test "x$OPENJDK_TARGET_OS" = xmacosx; then
-    # No X11 support on windows or macosx
+  if test "x$OPENJDK_TARGET_OS" = xwindows || test "x$OPENJDK_TARGET_OS" = xmacosx || test "x$OPENJDK_TARGET_OS" = xandroid; then
+    # No X11 support on windows, macosx or android
     NEEDS_LIB_X11=false
   else
     # All other instances need X11, even if building headless only, libawt still
"""
new = """@@ -42,9 +42,10 @@ m4_include([lib-tests.m4])
 AC_DEFUN_ONCE([LIB_DETERMINE_DEPENDENCIES],
 [
   # Check if X11 is needed
   if test "x$OPENJDK_TARGET_OS" = xwindows ||
      test "x$OPENJDK_TARGET_OS" = xmacosx ||
+     test "x$OPENJDK_TARGET_OS" = xandroid ||
      test "x$ENABLE_HEADLESS_ONLY" = xtrue; then
     NEEDS_LIB_X11=false
   else
     # All other instances need X11 for libawt.
"""
legacy = '  if test "x$OPENJDK_TARGET_OS" = xwindows || test "x$OPENJDK_TARGET_OS" = xmacosx; then\n    # No X11 support on windows or macosx'
modern = '  if test "x$OPENJDK_TARGET_OS" = xwindows ||\n     test "x$OPENJDK_TARGET_OS" = xmacosx ||\n     test "x$ENABLE_HEADLESS_ONLY" = xtrue; then'
if modern in source:
    assert text.count(old) == 1, "Unknown X11 patch"
    text = text.replace(old, new)
    header = "@@ -52,8 +52,8 @@ AC_DEFUN_ONCE([LIB_DETERMINE_DEPENDENCIES],"
    assert text.count(header) == 1, "Unknown fontconfig patch"
    text = text.replace(header, header.replace("+52,8", "+53,8"))
    patch.write_text(text)
    print("Rebased X11 patch for headless-only source")
elif legacy in source:
    print("Original X11 context retained")
else:
    raise SystemExit("Unrecognized X11 source context; manual rebase required")
text = image_script.read_text()
if text.count("--compress=0") != 1:
    raise SystemExit("Unexpected upstream jlink compression option")
image_script.write_text(text.replace("--compress=0", "--compress=zip-6"))
print("Enabled zip-6 module compression; original module set retained")
