#!/usr/bin/env bash
set -euo pipefail

VERSION="3.8.20"
PREFIX="/usr/local"
WORKDIR="/usr/local/src/python-${VERSION}-build"
TARBALL="Python-${VERSION}.tgz"
URL="https://www.python.org/ftp/python/${VERSION}/${TARBALL}"

mkdir -p "$WORKDIR"
cd "$WORKDIR"

if [ ! -f "$TARBALL" ]; then
  wget -O "$TARBALL" "$URL"
fi

if [ ! -d "Python-${VERSION}" ]; then
  tar -xzf "$TARBALL"
fi

cd "Python-${VERSION}"

./configure --prefix="$PREFIX" --with-ensurepip=install
make -j"$(nproc)"
make altinstall

"$PREFIX/bin/python3.8" --version
"$PREFIX/bin/python3.8" -m pip --version
