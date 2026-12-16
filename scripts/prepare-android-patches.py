#!/usr/bin/env python3
"""Adapt one known stale MojoLauncher hunk to the newer SYS_gettid block.
Fail closed for any unfamiliar source/patch; never skip rejected Android patches.
"""
import pathlib
import sys

src = pathlib.Path(sys.argv[1])
patch = pathlib.Path(sys.argv[2])
s = (src / "src/hotspot/os/linux/os_linux.cpp").read_text()
p = patch.read_text()
old = """#ifndef SYS_gettid
// i386: 224, amd64: 186, sparc: 143
  #if defined(__i386__)
    #define SYS_gettid 224
  #elif defined(__amd64__)
    #define SYS_gettid 186
  #elif defined(__sparc__)
    #define SYS_gettid 143
  #else
    #error "Define SYS_gettid for this architecture"
  #endif
"""
new = """#ifndef SYS_gettid
// i386: 224, amd64: 186
  #if defined(__i386__)
    #define SYS_gettid 224
  #elif defined(__amd64__)
    #define SYS_gettid 186
  #else
    #error "Define SYS_gettid for this architecture"
  #endif
"""
old_hunk = """@@ -479,12 +481,14 @@ bool os::Linux::get_tick_information(CPUPerfTicks* pticks, int which_logical_cpu
 
 #ifndef SYS_gettid
 // i386: 224, amd64: 186, sparc: 143
-  #if defined(__i386__)
+  #if defined(__i386__) || defined(__arm__)
     #define SYS_gettid 224
   #elif defined(__amd64__)
     #define SYS_gettid 186
   #elif defined(__sparc__)
     #define SYS_gettid 143
+  #elif defined(__arm64__) || defined(__aarch64__)
+    #define SYS_gettid 178
   #else
     #error "Define SYS_gettid for this architecture"
   #endif
"""
new_hunk = """@@ -479,10 +481,12 @@ bool os::Linux::get_tick_information(CPUPerfTicks* pticks, int which_logical_cpu
 
 #ifndef SYS_gettid
 // i386: 224, amd64: 186
-  #if defined(__i386__)
+  #if defined(__i386__) || defined(__arm__)
     #define SYS_gettid 224
   #elif defined(__amd64__)
     #define SYS_gettid 186
+  #elif defined(__arm64__) || defined(__aarch64__)
+    #define SYS_gettid 178
   #else
     #error "Define SYS_gettid for this architecture"
   #endif
"""
if s.count(old) == 1:
    print("Original SYS_gettid context present; preserving upstream patch.")
elif s.count(new) == 1 and p.count(old_hunk) == 1:
    patch.write_text(p.replace(old_hunk, new_hunk))
    print("Adapted SYS_gettid hunk to SPARC-free source; preserved ARM and ARM64 syscall numbers.")
else:
    raise SystemExit("Unrecognized SYS_gettid patch context; manual rebase required.")
