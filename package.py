# -*- coding: utf-8 -*-
"""Build a VSIX for this theme extension using only the Python standard library.

    python package.py            -> dist/lavender-dawn-theme-<version>.vsix

No npm, no network, no @vscode/vsce required.
"""
import json
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")

CONTENT_TYPES = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension=".json" ContentType="application/json"/>
  <Default Extension=".vsixmanifest" ContentType="text/xml"/>
  <Default Extension=".png" ContentType="image/png"/>
  <Default Extension=".md" ContentType="text/markdown"/>
</Types>
"""

MANIFEST = """<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="{name}" Version="{version}" Publisher="{publisher}" />
    <DisplayName>{displayName}</DisplayName>
    <Description xml:space="preserve">{description}</Description>
    <Tags>{tags}</Tags>
    <Categories>Themes</Categories>
    <GalleryFlags>Public</GalleryFlags>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{engine}" />
      <Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="ui" />
      <Property Id="Microsoft.VisualStudio.Code.ExtensionDependencies" Value="" />
    </Properties>
    <License>LICENSE</License>
  </Metadata>
  <Installation>
    <InstallationTarget Id="Microsoft.VisualStudio.Code" />
  </Installation>
  <Dependencies />
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" />
  </Assets>
</PackageManifest>
"""

INCLUDE = ["package.json", "README.md", "CHANGELOG.md", "LICENSE", "themes", "images"]


def collect(rel):
    path = os.path.join(ROOT, rel)
    if os.path.isfile(path):
        return [rel]
    out = []
    for dirpath, _, files in os.walk(path):
        for f in sorted(files):
            full = os.path.join(dirpath, f)
            out.append(os.path.relpath(full, ROOT).replace(os.sep, "/"))
    return sorted(out)


def main():
    pkg = json.load(open(os.path.join(ROOT, "package.json"), encoding="utf-8"))
    version, name = pkg["version"], pkg["name"]
    os.makedirs(DIST, exist_ok=True)
    out = os.path.join(DIST, "%s-%s.vsix" % (name, version))
    if os.path.exists(out):
        os.remove(out)

    manifest = MANIFEST.format(
        name=name, version=version,
        publisher=pkg["publisher"], displayName=pkg["displayName"],
        description=pkg["description"], tags=",".join(pkg.get("keywords", [])),
        engine=pkg["engines"]["vscode"],
    )

    files = []
    for rel in INCLUDE:
        files.extend(collect(rel))

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("extension.vsixmanifest", manifest)
        for rel in files:
            z.write(os.path.join(ROOT, rel), "extension/" + rel)

    print("built %s (%d files, %d bytes)" % (out, len(files), os.path.getsize(out)))


if __name__ == "__main__":
    sys.exit(main())
