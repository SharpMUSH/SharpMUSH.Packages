#!/usr/bin/env python3
"""Writes the README's package catalogue from index.yaml and each package.yaml.

Two generated blocks sit between marker comments in README.md:

- packages-gallery: each package's picture, with its logo (logo.svg) and title: shots/cover.webp (or .png, .jpg)
  when the package has one, else the first screenshot (an image under shots/) its README shows. Wikis and portal
  pages are left out of it, since the package they belong to is there.
- packages-table: every package, grouped by the `category` and `subcategory` its package.yaml declares.
  A bridge (`bridge: true`) is listed as an add-on of the package it joins, not as a row of its own, and so is
  a `-help-wiki` package.

index.yaml is the list of packages and their versions; package.yaml gives the title, category, subcategory,
kind and bridge flag. Add, bump or describe a package there and run this script.

    python3 tools/readme-packages-table.py          # rewrite README.md
    python3 tools/readme-packages-table.py --check  # fail if README.md is out of date
"""
import argparse
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
INDEX = ROOT / "index.yaml"
SHOT = re.compile(r"!\[[^\]]*\]\((?:\./)?(shots/[^)\s]+)\)")
LOGO = "logo.svg"
COVERS = ["shots/cover.webp", "shots/cover.png", "shots/cover.jpg"]
GALLERY_COLUMNS = 3

# Categories in reading order, with the line that says what each holds. A category not named here comes
# after these, in alphabetical order, with no line.
CATEGORIES = {
	"Game System": "Character sheets for tabletop systems, with checks, encounters, rules wikis and the add-ons that join them to +help, +config, +app and Duties.",
	"Roleplay": "Things to do between scenes: short adventures a party plays together, and random tables for the GM.",
	"Scenes": "Extra details for the Scene system.",
	"Community": "Ways for players to talk across the grid.",
	"Games": "Games to play inside the game.",
	"Themes": "Portal themes: a look for the whole site, chosen by staff for the game or by each player for themselves.",
	"Theme Styles": "Style packs: more choices for the theme editor's style settings, such as cursors and motions, for any theme to pick.",
	"Tile Maps": "Pictures for World maps: a set draws the land and the rooms of a map in its own style.",
	"Sounds": "Sound packs for the notification sounds players pick in Play and the client.",
}
UNCATEGORISED = "More packages"

# What a bridge adds, by the end of its package id, for the add-ons column.
ADDON_LABELS = [
	("-help", "+help"),
	("-help-wiki", "+help on the wiki"),
	("-config", "+config"),
	("-chargen", "+app"),
	("-scene", "scenes"),
	("-portal", "portal"),
]


def cell(text):
	return " ".join(str(text).split()).replace("|", "\\|")


def anchor(heading):
	"""The id GitHub gives a heading: lower case, punctuation but `-` and `_` dropped, spaces as `-`."""
	kept = "".join(c for c in heading.lower() if c.isalnum() or c in " -_")
	return kept.replace(" ", "-")


def cover(path):
	"""The package's cover picture, else the first screenshot its README shows, if it is in the package."""
	for name in COVERS:
		if (ROOT / path / name).is_file():
			return f"{path}/{name}"
	readme = ROOT / path / "README.md"
	if not readme.is_file():
		return None
	for shot in SHOT.findall(readme.read_text(encoding="utf-8")):
		if (ROOT / path / shot).is_file():
			return f"{path}/{shot}"
	return None


def load():
	index = yaml.safe_load(INDEX.read_text(encoding="utf-8"))
	packages = []
	for order, entry in enumerate(index["packages"]):
		path = entry["path"].rstrip("/")
		manifest = yaml.safe_load((ROOT / path / "package.yaml").read_text(encoding="utf-8"))
		packages.append({
			"order": order,
			"path": path,
			"id": entry["package"],
			"version": entry["version"],
			"description": entry["description"],
			"title": manifest.get("title") or entry.get("name") or entry["package"],
			"category": manifest.get("category") or UNCATEGORISED,
			"subcategory": manifest.get("subcategory"),
			"kind": manifest.get("kind"),
			"bridge": bool(manifest.get("bridge")) or entry["package"].endswith("-help-wiki"),
			"wiki": "wiki_collection_name" in manifest,
			"depends": [d["package"] for d in manifest.get("depends") or [] if isinstance(d, dict) and "package" in d],
			"cover": cover(path),
			"logo": f"{path}/{LOGO}" if (ROOT / path / LOGO).is_file() else None,
		})
	return packages


def host_of(bridge, by_id):
	"""The package a bridge belongs under: a package it depends on in its own subcategory (a sheet, for a Duties roll
	provider), else the one its id begins with, else the first package it depends on."""
	for dep in bridge["depends"]:
		host = by_id.get(dep)
		if host and not host["bridge"] and bridge["subcategory"] and host["subcategory"] == bridge["subcategory"]:
			return host
	candidates = [p for p in by_id.values() if not p["bridge"] and bridge["id"].startswith(p["id"] + "-")]
	if candidates:
		return max(candidates, key=lambda p: len(p["id"]))
	for dep in bridge["depends"]:
		if dep in by_id and not by_id[dep]["bridge"]:
			return by_id[dep]
	return None


def addon_label(bridge, host):
	rest = bridge["id"][len(host["id"]):] if bridge["id"].startswith(host["id"] + "-") else None
	for suffix, label in ADDON_LABELS:
		if rest == suffix:
			return label
	if bridge["id"].startswith("duties-"):
		return "Duties"
	return bridge["title"]


def package_cell(package):
	name = f"[{cell(package['title'])}]({package['path']}/)"
	if package["logo"]:
		name = f'<img src="{package["logo"]}" alt="" width="20" /> {name}'
	badge = {"theme": " · theme", "application": " · portal page", "sound_pack": " · sound pack", "theme_style": " · style pack"}.get(package["kind"], "")
	if package["wiki"]:
		badge = " · wiki"
	return f"{name}<br><sub>`{package['id']}`{badge}</sub>"


def addons_cell(addons):
	return " · ".join(f"[{label}]({b['path']}/)" for label, b in sorted(addons, key=lambda a: a[0].lower()))


def groups(packages):
	by_id = {p["id"]: p for p in packages}
	addons = {p["id"]: [] for p in packages}
	rows = []
	for package in packages:
		host = host_of(package, by_id) if package["bridge"] else None
		if host is None:
			rows.append(package)
		else:
			addons[host["id"]].append((addon_label(package, host), package))

	order = list(CATEGORIES) + sorted({p["category"] for p in rows} - set(CATEGORIES))
	result = []
	for category in order:
		members = [p for p in rows if p["category"] == category]
		if not members:
			continue
		subcategories = []
		for package in members:
			if package["subcategory"] not in subcategories:
				subcategories.append(package["subcategory"])
		subcategories.sort(key=lambda s: (s is not None, (s or "").lower()))
		# Within a subcategory the package with the most add-ons (the sheet) leads, then index.yaml's order.
		result.append((category, [
			(s, sorted((p for p in members if p["subcategory"] == s), key=lambda p: (-len(addons[p["id"]]), p["order"])))
			for s in subcategories]))
	return result, addons


def table(packages):
	grouped, addons = groups(packages)
	lines = []
	counts = " · ".join(
		f"[{category}](#{anchor(category)}) ({sum(len(m) for _, m in subs)})" for category, subs in grouped)
	lines.append(f"**{len(packages)} packages:** {counts}")
	for category, subcategories in grouped:
		lines += ["", f"### {category}"]
		if category in CATEGORIES:
			lines += ["", CATEGORIES[category]]
		has_addons = any(addons[p["id"]] for _, members in subcategories for p in members)
		has_subcategory = any(s is not None for s, _ in subcategories)
		header = ["Package", "Version", "What it does"]
		if has_subcategory:
			header.insert(0, "System")
		if has_addons:
			header.append("Add-ons")
		lines += ["", "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
		for subcategory, members in subcategories:
			for i, package in enumerate(members):
				row = [package_cell(package), cell(package["version"]), cell(package["description"])]
				if has_subcategory:
					row.insert(0, f"**{cell(subcategory)}**" if subcategory and i == 0 else "")
				if has_addons:
					row.append(addons_cell(addons[package["id"]]))
				lines.append("| " + " | ".join(row) + " |")
	return "\n".join(lines)


def gallery(packages):
	grouped, _ = groups(packages)
	in_order = [p for _, subcategories in grouped for _, members in subcategories for p in members]
	covered = [p for p in in_order if p["cover"] and p["kind"] != "application" and not p["wiki"]]
	if not covered:
		return "_No package has a picture yet._"
	lines = ["<table>"]
	for start in range(0, len(covered), GALLERY_COLUMNS):
		lines.append("<tr>")
		for package in covered[start:start + GALLERY_COLUMNS]:
			title = package["title"].replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")
			logo = f'<img src="{package["logo"]}" alt="" width="24" /> ' if package["logo"] else ""
			lines.append(
				f'<td align="center" valign="top" width="33%"><a href="{package["path"]}/">'
				f'<img src="{package["cover"]}" alt="{title}" width="100%" /><br>{logo}<b>{title}</b></a></td>')
		lines.append("</tr>")
	lines.append("</table>")
	return "\n".join(lines)


def replace(readme, name, body):
	begin = f"<!-- {name}:begin (generated by tools/readme-packages-table.py) -->"
	end = f"<!-- {name}:end -->"
	start = readme.find(begin)
	stop = readme.find(end)
	if start < 0 or stop < start:
		sys.exit(f"README.md: the markers {begin!r} and {end!r} are missing or out of order.")
	return readme[: start + len(begin)] + "\n" + body + "\n" + readme[stop:]


def render(readme):
	packages = load()
	readme = replace(readme, "packages-gallery", gallery(packages))
	return replace(readme, "packages-table", table(packages))


def main():
	parser = argparse.ArgumentParser(allow_abbrev=False)
	parser.add_argument("--check", action="store_true", help="fail if README.md is out of date")
	args = parser.parse_args()
	current = README.read_text(encoding="utf-8")
	wanted = render(current)
	if args.check:
		if current != wanted:
			print("::error file=README.md::The package catalogue is out of date. Run: python3 tools/readme-packages-table.py")
			return 1
		print("README package catalogue matches index.yaml and the manifests.")
		return 0
	if current != wanted:
		README.write_text(wanted, encoding="utf-8")
		print("README.md updated.")
	return 0


if __name__ == "__main__":
	sys.exit(main())
