#!/usr/bin/env bash
# Writes the wiki pages of every -help-wiki package from its system's +help topics.
#
#   tools/help-wiki.sh <SharpMUSH checkout>           # write the pages
#   tools/help-wiki.sh <SharpMUSH checkout> --check   # fail when a page is out of date
#
# The pages are written by tools/HelpWiki in the SharpMUSH repository. It reads one directory of packages, and a topic
# here may point at one of a package that comes with the server, so it gets a directory that holds both.
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
engine=$(cd "${1:?Give the path of a SharpMUSH checkout.}" && pwd)
both=$(mktemp -d)
trap 'rm -r "$both"' EXIT
for manifest in "$engine"/examples/packages/*/package.yaml "$here"/*/package.yaml; do
	package=$(dirname "$manifest")
	ln -s "$package" "$both/$(basename "$package")"
done
cd "$engine"
dotnet run --project tools/HelpWiki -- "$both" "${@:2}"
