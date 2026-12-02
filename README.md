# Soldank++ assets

Runtime assets for [Soldank++](https://github.com/soldank-plus-plus/soldank-plus-plus).

- [OpenSoldat/](OpenSoldat/) contains a pinned copy of OpenSoldat's base repository. See the [attribution notice](OpenSoldat/NOTICE.md) for provenance, credits, and licenses.
- [Soldank++/](Soldank%2B%2B/) holds project-specific files and documents where to add assets to future releases.

## Install

Download the attached `soldankpp-assets.zip` from the [GitHub Releases page](https://github.com/soldank-plus-plus/spp-assets/releases) and extract it into the directory containing the Soldank++ binaries. The ZIP puts directories such as `maps/`, `anims/`, and `objects/`, along with the font and weapon configs, directly beside the binaries. Attribution and license files are in `licenses/`. GitHub's automatic source archives contain the repository tree.

The ZIP uses OpenSoldat's weapon configs. The legacy Soldat 1.7.1 configs in this repository have different settings and are recorded separately pending verification of their redistribution terms.

## Build and release

Run `python3 create_release.py` to build `soldankpp-assets.zip` in the repository root. Pushing a version tag such as `v1.0.0` runs the same script and attaches the ZIP to the tag's GitHub Release.
