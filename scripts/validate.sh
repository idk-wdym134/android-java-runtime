#!/usr/bin/env bash
set -euo pipefail
archive="$1"
xz -t "$archive"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
tar -xJf "$archive" -C "$tmp"
test -f "$tmp/release"
test -f "$tmp/bin/java"
test -f "$tmp/lib/modules"
test -f "$tmp/lib/server/libjvm.so"
grep -E '^JAVA_VERSION="25([.+-]|")' "$tmp/release"
grep -E '^OS_ARCH="(aarch64|arm64)"' "$tmp/release"
readelf -h "$tmp/bin/java" | grep AArch64
readelf -h "$tmp/lib/server/libjvm.so" | grep AArch64
readelf -l "$tmp/bin/java" | grep -E '/system/bin/linker64|/apex/[^ ]*/bin/linker64'
readelf -d "$tmp/lib/server/libjvm.so" | grep -E 'Shared library: \[libc.so\]'
cat "$tmp/release"
