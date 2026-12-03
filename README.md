# TurnRelay iOS client build

This repository contains the reproducible build wrapper for a custom SagerNet sing-box-for-apple client with the native TurnRelay outbound registered in Libbox.

## Architecture

iOS Packet Tunnel (SFI) -> native sing-box `turnrelay` outbound -> VK Calls TURN transport -> TurnRelay Exit Server on the user's VPS -> Internet.

The VPS server is separate from this repository. The iOS app is built on a GitHub-hosted macOS runner; the VPS is not used for Xcode builds.

## Security

Never commit any of the following:
- VK call/join URLs
- TurnRelay pre-shared password
- server private keys or DTLS certificate
- user provisioning profiles, signing certificates, or P12 files

The workflow creates an **unsigned** IPA artifact. A usable iOS VPN app must be signed with a provisioning profile that authorizes the `packet-tunnel-provider` Network Extension entitlement and the configured App Group for both the app and its packet-tunnel extension. Ordinary IPA signing without those entitlements is not sufficient.

## Build

Open **Actions → Build TurnRelay iOS** and run the workflow, or push a change to `main`.

Artifacts are published as `turnrelay-sfi-unsigned-ipa`.

## Upstream components

- https://github.com/SagerNet/sing-box-for-apple
- https://github.com/SagerNet/sing-box
- https://github.com/romanrublev/turnrelay
