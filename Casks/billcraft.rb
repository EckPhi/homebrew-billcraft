cask "billcraft" do
  version "2.8.0"
  sha256 "f703123b99fa5224ae9c5ab50bea37b1daa0930c2fa1121208894e989eee4e88"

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
