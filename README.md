# BillCraft Homebrew tap

Install [BillCraft](https://github.com/EckPhi/billcraft) on Apple Silicon Macs using Homebrew.

## Installation

```sh
brew install --cask EckPhi/billcraft/billcraft
```

## Upgrades

```sh
brew upgrade --cask EckPhi/billcraft/billcraft
```

## First launch

BillCraft is ad-hoc signed, but not Apple-notarized. Homebrew checks the pinned SHA-256 of the release DMG. An ad-hoc signature verifies bundle integrity, not the publisher's identity. The cask does not remove quarantine or change Gatekeeper settings.

If you explicitly trust the release and want to avoid the System Settings approval, you can verify the installed bundle and remove quarantine **only from BillCraft**:

```sh
codesign --verify --deep --strict /Applications/BillCraft.app &&
  xattr -dr com.apple.quarantine /Applications/BillCraft.app
```

Use the actual app path if you chose a custom Homebrew app directory. Repeat after upgrades if needed. This is a per-app exception, not notarization; Gatekeeper stays enabled. If Homebrew rejects the unnotarized cask, use the DMG from [GitHub Releases](https://github.com/EckPhi/billcraft/releases) and macOS's usual first-launch approval instead.

## Automatic updates

The hourly workflow checks the latest stable BillCraft release, verifies new DMGs against GitHub's SHA-256 asset digest, and automatically commits the new version and checksum. It also supports manual execution from Actions. Prereleases and downgrades are excluded; an altered digest for the same version requires manual review. No Apple Developer subscription or cross-repository token is required.
