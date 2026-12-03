# Telegram Android 13.4.1 integration

NixgramX Beta at `d1df94d8` moves from Telegram Android 13.4.0 (7371) to 13.4.1 (7382), commit `f816ca5b092c3c0a6dd91532685c43e1c621f4be`. The base includes PR #249 and PR #250.

- Integrate Telegram database schema 184, including the dialog sort index and deferred indexes for large databases.
- Integrate the new attachment gallery provider, list paging and scan changes, updated FFmpeg assets, and native Rust bundle.
- Adapt media routing to the upstream WebRTC Java audio device. Keep the NixgramX option for group call media volume.
- Keep the NixgramX tab positions and user-configured folder swipes. Retain the custom startup, diagnostics removal, and dialogs search fixes.

See the Android CI run for build results. Device validation covers upgrades with an existing database, attachment selection, notifications, and audio routing.
