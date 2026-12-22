cask "billcraft" do
  version "2.7.0"
  sha256 "e64b051b16ccc73139d1d5b0858cd9ba13e04941c8af8a58a35c4dce18a5b05c"

  url "https://github.com/EckPhi/billcraft/releases/download/v#{version}/BillCraft-macOS-arm64.dmg"
  name "BillCraft"
  desc "Collect and manage invoices from websites, email, and PDF uploads"
  homepage "https://github.com/EckPhi/billcraft"

  depends_on arch: :arm64
  app "BillCraft.app"

  caveats <<~EOS
    BillCraft is ad-hoc signed, not Apple-notarized.
    If you explicitly trust this release and want to skip the first-launch
    approval, see https://github.com/EckPhi/billcraft/blob/main/docs/setup.md#macos-installation
    Gatekeeper settings are not changed by this cask.
  EOS
end
