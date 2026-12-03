<p align="center">
  <img src="docs/logo.png" width="112" height="112" alt="UI logo">
</p>

<h1 align="center">UI</h1>

<p align="center"><b>English</b> · <a href="README.ru.md">Русский</a></p>

<p align="center"><b>One button.</b> Paste your provider's key and connect.<br>
A client for Xray subscriptions and configs on iPhone, iPad, Mac, Android, Android TV, Windows and Linux.</p>

<p align="center">
  <a href="https://uiapp.org/"><img src="https://img.shields.io/badge/Website-uiapp.org-ff6a00?style=flat-square" alt="Website"></a>
  <a href="https://uiapp.org/help/"><img src="https://img.shields.io/badge/Help-how_to_use-2a2928?style=flat-square" alt="Help"></a>
  <a href="https://uiapp.org/help/#report-problem"><img src="https://img.shields.io/badge/Report_a_problem-in_the_app-2a2928?style=flat-square" alt="Report a problem"></a>
  <a href="https://ui-panel.org/docs/"><img src="https://img.shields.io/badge/Providers-documentation-2a2928?style=flat-square" alt="For providers"></a>
  <img src="https://img.shields.io/badge/App_Store-coming_soon-555555?style=flat-square" alt="App Store — coming soon">
</p>

<p align="center">
  <img src="docs/screen-1.png" width="260" alt="Main screen: the glass power button, connected">
  <img src="docs/screen-2.png" width="260" alt="“Paste your key” sheet: a subscription is added from the clipboard in one tap">
  <img src="docs/screen-3.png" width="260" alt="Fastest server and the server list">
</p>

UI does not sell subscriptions and is not tied to any service. You get your key — a subscription link — from your
own provider (in their bot or account page) and paste it into the app. From there the app picks the fastest server
by itself and switches to a working one if the current server stops responding.

## Downloads

### Phones, tablets and TV

| Platform | Link |
|:--|:--|
| iPhone, iPad, Mac | App Store — coming soon |
| Android | [UI.apk](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI.apk) — works on every device |
| Android TV, older set-top boxes | [UI-armeabi-v7a.apk](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-armeabi-v7a.apk) |

Smaller single-architecture builds: [arm64-v8a](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-arm64-v8a.apk) —
almost every modern phone, [x86_64](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-x86_64.apk) —
emulators and rare tablets.

### Desktop

| Platform | File |
|:--|:--|
| Windows 10 and 11 (x64) | [UI-windows-x64.zip](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-windows-x64.zip) |
| Windows on ARM | [UI-windows-arm64.zip](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-windows-arm64.zip) |
| Linux (x64) | [UI-linux-x64.tar.gz](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-linux-x64.tar.gz) |
| Linux (ARM64) | [UI-linux-arm64.tar.gz](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-linux-arm64.tar.gz) |

Every version is on the [Releases](https://github.com/uiapp-org/ui-platforms/releases) page. Each release has a
`SHA256SUMS` file: check it with `shasum -a 256 -c SHA256SUMS` on macOS and Linux or `Get-FileHash` in PowerShell on
Windows.

> [!NOTE]
> **Windows.** The app is not signed with a publisher certificate yet, so on first launch Windows shows “Windows
> protected your PC”: click **More info**, then **Run anyway**. Tunnel mode needs administrator rights.

**Linux.** Unpack the archive and run the installer from it: `tar -xzf UI-linux-x64.tar.gz`, then
`sudo ./install.sh` inside the unpacked folder. It puts the app into `/opt/uiapp` and adds it to the app menu.

## Updates

The app tells you about a new version itself: a “New version available” banner with an **Update** button appears on
the main screen. On iPhone, iPad and Mac updates come from the App Store.

On Android you can also update with [Obtainium](https://github.com/ImranR98/Obtainium): import
[obtainium.json](obtainium.json) or add the source manually:

| Setting | Value |
|:--|:--|
| Source | `https://github.com/uiapp-org/ui-platforms` |
| Filter release titles by regular expression | `^Android v[0-9]+\.[0-9]+\.[0-9]+$` |
| Filter APKs by regular expression | `^UI\.apk$` |
| Verify latest tag | **off** — Android and desktop have their own version numbers |

Android releases are tagged `android-vX.Y.Z` (title “Android vX.Y.Z”), desktop releases `desktop-vX.Y.Z`. Every
Android version is signed with the same key, so a new version installs over the old one and keeps your subscriptions.

## Features

| | Phones and TV | Desktop |
|:--|:-:|:-:|
| **Subscriptions** — by link, from the clipboard in one tap, by QR code, or with your provider's “Connect” button; they refresh by themselves | ✅ | ✅ |
| **Your own servers** — paste a single server link (`vless://`, `vmess://`, `trojan://`, `ss://`, `hysteria2://`, `wireguard://`, `socks://`), several links or a ready Xray config; they go to the “My servers” group | ✅ | ✅ |
| **Real latency** — measured through each server from your device, so a server that accepts connections but passes no traffic shows “no response” | ✅ | ✅ |
| **Fastest server** — the app measures latency and connects to the best one | ✅ | ✅ |
| **Automatic failover** to a working server when the current one stops passing traffic | ✅ | ✅ |
| **Routing profiles** — what goes direct, what goes through the server, what is blocked | ✅ | ✅ |
| **Ready-made Xray configs** from the subscription, including balancers | ✅ | ✅ |
| **Fragmentation, noise, mux and DNS choice** | ✅ | ✅ |
| **Per-app routing** — choose which apps go through the server | Android | ✅ |
| **Mode** — all traffic (“Tunnel”) or only browsers and apps that use the system proxy | — | ✅ |
| **Leak protection** — apps can't reach the internet while disconnected | Android, iPhone | Windows |
| **Send a subscription to your TV** by QR code over the same Wi-Fi | ✅ | ✅ |
| **Backup** of your subscriptions in a password-protected file | ✅ | ✅ |
| **Look** — light and dark themes, five languages: English, Русский, فارسی, 简体中文, Türkmençe | ✅ | ✅ |

**Protocols:** VLESS (including Reality and XTLS Vision), VMess, Trojan, Shadowsocks, Hysteria 2, WireGuard, SOCKS,
and ready-made Xray JSON configs. The core is Xray.

## For providers

A provider can make the app look like their own: their logo next to the subscription name, their color,
announcements, renewal reminders and notifications to their users. See the
[provider documentation](https://ui-panel.org/docs/) (in Russian) — plans and the provider account are there as well.

## Problems and suggestions

Write straight from the app: **Settings → Help → Report a problem**. You can attach the connection log — server
addresses, links and keys are stripped from it on your device before anything is sent. Answers to common questions are
in the [help](https://uiapp.org/help/#faq) (in Russian).

## Legal

[Terms of use](https://uiapp.org/terms/) · [Privacy policy](https://uiapp.org/privacy/) ·
[Third-party licenses](https://uiapp.org/licenses/) (in Russian)

This repository contains no source code — only builds, download links and release information.
© 2026 SCULPTURE STUDIO LIMITED · [privacy@uiapp.org](mailto:privacy@uiapp.org)
