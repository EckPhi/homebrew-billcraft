cask "billcraft" do
  version "2.7.1"
  sha256 "c531eaa11396eaa33e7e971450a3be1cd080f24de2153d996212d6ee1dc1aed6"

  url "https://github.com/EckPhi/billcraft/releases/download/v#{version}/BillCraft-macOS-arm64.dmg"
  name "BillCraft"
  desc "Collect and manage invoices from websites, email, and PDF uploads"
  homepage "https://github.com/EckPhi/billcraft"

  depends_on arch: :arm64
  app "BillCraft.app"

  caveats <<~EOS
    BillCraft is ad-hoc signed, not Apple-notarized.
    If you explicitly trust this release and want to skip the first-launch
    approval, see https://github.com/EckPhi/homebrew-billcraft#first-launch
    Gatekeeper settings are not changed by this cask.
  EOS
end
