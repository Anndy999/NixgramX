# Telegram Android 13.4.0 integration

The integration starts at NixgramX public Beta 1366. The upstream range begins at Telegram 13.2.2 (7303), includes 13.3.1 (7346), and ends at Telegram 13.4.0 (7371), commit `378037ad3c81fe838d8e16fbf3af0b4b58e9f0df`. This branch incorporates the 13.3.1 preparation in PR #247.

- Integrate the Media3 included build and the WebRTC Android library. Keep the NixgramX application ID, updater pointers, build inputs, and release signing configuration.
- Keep NixgramX download settings and update-file reference refresh, and connect the upstream speech-model reference refresh to the same loader.
- Adapt the local composer and search layout to the new input, dialog, and navigation paths. Connect the configured round-video camera direction and group-call bitrate to the new recording and call implementations.
- The translated-input capture experiment remains a separate diagnostic draft in PR #236.

Android CI and release validation are required before distribution. Recorder, group-call bitrate, device keyboard performance, and account-gated features need device coverage.
