<!-- nixgramx-upstream-sync -->
# Telegram Upstream Sync

## From
- Telegram old base version: 13.4.1
- old commit: f816ca5b092c3c0a6dd91532685c43e1c621f4be

## To
- Telegram new version: 13.4.3
- new build: 7403
- new commit: ac44f6f261e74c46f0775e87860fd06669e61b09

## Sync result
- changed files count: 157
- clean applied files: 149
- conflict/adaptation files: 8

## Clean applied files
- TMessagesProj/jni/image.cpp
- TMessagesProj/jni/prebuild/build_rust_bundle.sh
- TMessagesProj/jni/prebuild/include/RUST_BUNDLE_COMMITS
- TMessagesProj/jni/prebuild/include/tinyasr/tinyasr.h
- TMessagesProj/jni/prebuild/lib/arm64-v8a/libtgrust.a
- TMessagesProj/jni/prebuild/lib/armeabi-v7a/libtgrust.a
- TMessagesProj/jni/prebuild/lib/x86/libtgrust.a
- TMessagesProj/jni/prebuild/lib/x86_64/libtgrust.a
- TMessagesProj/jni/tinyasr
- TMessagesProj/jni/tinyasr_jni.c
- TMessagesProj/jni/tinylid
- TMessagesProj/jni/twidget/twidget-seccomp.cpp
- TMessagesProj/src/main/java/org/telegram/messenger/AndroidUtilities.java
- TMessagesProj/src/main/java/org/telegram/messenger/ApplicationLoader.java
- TMessagesProj/src/main/java/org/telegram/messenger/ChatThemeController.java
- TMessagesProj/src/main/java/org/telegram/messenger/DatabaseMigrationHelper.java
- TMessagesProj/src/main/java/org/telegram/messenger/FileRefController.java
- TMessagesProj/src/main/java/org/telegram/messenger/ImageLoader.java
- TMessagesProj/src/main/java/org/telegram/messenger/MessageObject.java
- TMessagesProj/src/main/java/org/telegram/messenger/MessagesController.java
- TMessagesProj/src/main/java/org/telegram/messenger/MessagesStorage.java
- TMessagesProj/src/main/java/org/telegram/messenger/NotificationCenter.java
- TMessagesProj/src/main/java/org/telegram/messenger/SendMessagesHelper.java
- TMessagesProj/src/main/java/org/telegram/messenger/SharedConfig.java
- TMessagesProj/src/main/java/org/telegram/messenger/Utilities.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/ActionBar.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/ActionBarLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/ActionBarMenuItem.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/ActionBarMenuSlider.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/MenuOverlayHost.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/MessageDrawable.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/SimpleActionBar.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/SimpleActionBarDoneButton.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/SimpleActionBarMenu.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/SimpleActionBarMenuOverlay.java
- TMessagesProj/src/main/java/org/telegram/ui/ActionBar/Theme.java
- TMessagesProj/src/main/java/org/telegram/ui/Business/ChatAttachAlertQuickRepliesLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Cells/ChatMessageCell.java
- TMessagesProj/src/main/java/org/telegram/ui/Cells/ChatMessageLinkPreview.java
- TMessagesProj/src/main/java/org/telegram/ui/Cells/ChatMessageTransitionParams.java
- TMessagesProj/src/main/java/org/telegram/ui/Cells/FeedItemCell.java
- TMessagesProj/src/main/java/org/telegram/ui/Cells/PatternCell.java
- TMessagesProj/src/main/java/org/telegram/ui/Cells/PhotoAttachPhotoCell.java
- TMessagesProj/src/main/java/org/telegram/ui/Cells/ThemePreviewMessagesCell.java
- TMessagesProj/src/main/java/org/telegram/ui/Cells/ThemesHorizontalListCell.java
- TMessagesProj/src/main/java/org/telegram/ui/Cells/WallpaperCell.java
- TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java
- TMessagesProj/src/main/java/org/telegram/ui/ChatBackgroundDrawable.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/AnimatedMultilineTextDrawable.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/AttachSheetChrome.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/AttachSheetDialog.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/AttachSheetMetrics.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/BulletinFactory.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatActivityEnterView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertAudioLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertColorsLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertContactsLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertDocumentLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertEmojiLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertGramLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertHeader.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertLocationLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertPhotoLayoutPreview.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertPollLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachRestrictedLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatThemeBottomSheet.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/EdgeEffectTrackerFactory.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/EditTextBoldCursor.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/EditTextEmoji.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/MapGlassSnapshot.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/MessagePreviewView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/MotionBackgroundDrawable.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/MotionBackgroundPaint.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/Paint/Views/LPhotoPaintView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/PasscodeView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/RecyclerListView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ShareAlert.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/SizeNotifierFrameLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ThemePreviewDrawable.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ThemeSmallPreviewView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/TranscribeButton.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/WebPlayerView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/chat/WallpaperBitmapProvider.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/glass/GlassTabView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/inset/WindowAnimatedInsetsProvider.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/inset/WindowInsetsStateHolder.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/voip/GroupCallMiniTextureView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/voip/PrivateVideoPreviewDialog.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/voip/PrivateVideoPreviewDialogNew.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/voip/VoIPTextureView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/voip/VoIpGradientLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/DebugSettingsActivity.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/Dictation.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/DictationAsr.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/DictationAudio.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/DictationController.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/DictationLanguages.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/DictationLid.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/DictationModels.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/DictationRecognizer.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/FitHintText.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/LiveCaptions.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/SpeechSettingsActivity.java
- TMessagesProj/src/main/java/org/telegram/ui/EditWidgetActivity.java
- TMessagesProj/src/main/java/org/telegram/ui/Gifts/GiftMessageBottomSheet.java
- TMessagesProj/src/main/java/org/telegram/ui/Gifts/SendGiftSheet.java
- TMessagesProj/src/main/java/org/telegram/ui/NewsActivity.java
- TMessagesProj/src/main/java/org/telegram/ui/PhotoViewer.java
- TMessagesProj/src/main/java/org/telegram/ui/PrivacyControlActivity.java
- TMessagesProj/src/main/java/org/telegram/ui/SecretVoicePlayer.java
- TMessagesProj/src/main/java/org/telegram/ui/SelectAnimatedEmojiDialog.java
- TMessagesProj/src/main/java/org/telegram/ui/Stars/StarGiftPreviewSheet.java
- TMessagesProj/src/main/java/org/telegram/ui/Stories/recorder/PreviewView.java
- TMessagesProj/src/main/java/org/telegram/ui/Stories/recorder/SelectAudioAlert.java
- TMessagesProj/src/main/java/org/telegram/ui/Stories/recorder/StoryCaptions.java
- TMessagesProj/src/main/java/org/telegram/ui/ThemePreviewActivity.java
- TMessagesProj/src/main/java/org/telegram/ui/VoiceLive/VoiceFieldOverlay.java
- TMessagesProj/src/main/java/org/telegram/ui/VoiceLive/VoiceLiveController.java
- TMessagesProj/src/main/java/org/telegram/ui/VoiceLive/VoiceLiveOverlay.java
- TMessagesProj/src/main/java/org/telegram/ui/Wallet/WalletChatSendTransition.java
- TMessagesProj/src/main/java/org/telegram/ui/Wallet/WalletSendTransition.java
- TMessagesProj/src/main/java/org/telegram/ui/Wallet/WalletStakingUI.java
- TMessagesProj/src/main/java/org/telegram/ui/bots/ChatAttachAlertBotWebViewLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/iv/ChatAttachAlertRichLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/iv/RichEditorToolbar.java
- TMessagesProj/src/main/java/org/telegram/ui/recyclerview/ChatListItemAnimator.java
- TMessagesProj/src/main/java/org/telegram/utils/gallery/GallerySnapshot.java
- TMessagesProj/src/main/java/org/telegram/utils/gallery/GalleryStore.java
- TMessagesProj/src/main/java/org/telegram/utils/glass/BaseFragmentSimpleGlass.java
- TMessagesProj/src/main/java/org/telegram/utils/glass/GlassCaptureSignature.java
- TMessagesProj/src/main/java/org/telegram/utils/glass/GlassEngine.java
- TMessagesProj/src/main/java/org/telegram/utils/glass/fade/GlassFadeBlurredDrawable.java
- TMessagesProj/src/main/java/org/telegram/utils/glass/positions/GlassPositionsMerger.java
- TMessagesProj/src/main/java/org/telegram/utils/recorder/audio/AudioRecordingSession.java
- TMessagesProj/src/main/java/org/telegram/utils/recorder/round/RoundVideoSession.java
- TMessagesProj/src/main/java/org/telegram/utils/twidget/WidgetRemoteEngine.java
- TMessagesProj/src/main/java/org/telegram/utils/wallpaper/drawable/AgslRenderers.java
- TMessagesProj/src/main/java/org/telegram/utils/wallpaper/drawable/ComposeRenderers.java
- TMessagesProj/src/main/java/org/telegram/utils/wallpaper/drawable/MotionBackgroundDrawable.java
- TMessagesProj/src/main/java/org/telegram/utils/wallpaper/drawable/PlainRenderers.java
- TMessagesProj/src/main/java/org/telegram/utils/wallpaper/drawable/ShaderCache.java
- TMessagesProj/src/main/java/org/telegram/utils/wallpaper/drawable/TwoPassRenderers.java
- TMessagesProj/src/main/java/org/telegram/utils/wallpaper/drawable/WallpaperFrame.java
- TMessagesProj/src/main/java/org/telegram/utils/wallpaper/drawable/WallpaperMemos.java
- TMessagesProj/src/main/java/org/telegram/utils/wallpaper/drawable/WallpaperRenderer.java
- TMessagesProj/src/main/res/drawable/news_arrow_up.xml
- TMessagesProj/src/main/res/raw/wallpaper_neg_intensity.agsl
- TMessagesProj/src/main/res/raw/wallpaper_pos_intensity.agsl
- gradle.properties

## Conflict/adaptation files — TODO
- TMessagesProj/src/main/java/org/telegram/ui/ChannelAdminLogActivity.java — Identity/build/layout policy: explicit adaptation required; docs/upstream-sync-todo/00046.patch
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlert.java — Three-way conflict or unsupported change: keep local file; adapt upstream delta; docs/upstream-sync-todo/00055.patch
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertPhotoLayout.java — Three-way conflict or unsupported change: keep local file; adapt upstream delta; docs/upstream-sync-todo/00064.patch
- TMessagesProj/src/main/java/org/telegram/ui/Components/VideoPlayer.java — Three-way conflict or unsupported change: keep local file; adapt upstream delta; docs/upstream-sync-todo/00084.patch
- TMessagesProj/src/main/java/org/telegram/ui/Components/blur3/utils/Blur3Utils.java — Three-way conflict or unsupported change: keep local file; adapt upstream delta; docs/upstream-sync-todo/00086.patch
- TMessagesProj/src/main/java/org/telegram/ui/DialogsActivity.java — Three-way conflict or unsupported change: keep local file; adapt upstream delta; docs/upstream-sync-todo/00097.patch
- TMessagesProj/src/main/java/org/telegram/ui/ProfileActivity.java — Three-way conflict or unsupported change: keep local file; adapt upstream delta; docs/upstream-sync-todo/00115.patch
- TMessagesProj/src/main/res/values/strings.xml — Identity/build/layout policy: explicit adaptation required; docs/upstream-sync-todo/00155.patch

## Submodule changes
- TMessagesProj/jni/tinyasr: ['160000', 'commit', '890dcd172bbcb04db72b5539b44c519a920670a4'] -> ['160000', 'commit', '5144cc9dc6251fc6f451d59f3431e1664ab07fc3']
- TMessagesProj/jni/tinylid: ['160000', 'commit', 'dc720ee2289ff0cbf5959a888294be1b928ac072'] -> ['160000', 'commit', '5fea3f090665ecec763589a5b1c5af43595e3e6d']

## Dependency changes
- gradle.properties

## High-risk areas
- TMessagesProj/src/main/java/org/telegram/messenger/ApplicationLoader.java
- TMessagesProj/src/main/java/org/telegram/messenger/MessagesController.java
- TMessagesProj/src/main/java/org/telegram/messenger/NotificationCenter.java
- TMessagesProj/src/main/java/org/telegram/messenger/SendMessagesHelper.java
- TMessagesProj/src/main/java/org/telegram/messenger/SharedConfig.java
- TMessagesProj/src/main/java/org/telegram/ui/Cells/ChatMessageCell.java
- TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatActivityEnterView.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/ChatAttachAlertAudioLayout.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/VideoPlayer.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/voip/PrivateVideoPreviewDialog.java
- TMessagesProj/src/main/java/org/telegram/ui/Components/voip/PrivateVideoPreviewDialogNew.java
- TMessagesProj/src/main/java/org/telegram/ui/Dictation/DictationAudio.java
- TMessagesProj/src/main/java/org/telegram/ui/Stories/recorder/SelectAudioAlert.java
- TMessagesProj/src/main/java/org/telegram/utils/recorder/audio/AudioRecordingSession.java
- TMessagesProj/src/main/java/org/telegram/utils/recorder/round/RoundVideoSession.java

## NixgramX preservation
- package name preserved: app.nixgramx.android (identity files retained)
- branding preserved: identity files retained; runtime Not tested
- FCM preserved: config retained; runtime Not tested
- signing config preserved: build files / keystores retained
- API credential injection and Telegram channel configuration: retained; integration Not tested
- updater preserved: local hooks retained; Not tested
- translation preserved: no conflict overwrite; Not tested
- deleted-message features preserved: no conflict overwrite; Not tested
- NagramX feature hooks and stability fixes preserved: three-way application only; semantic verification Not tested

## Checks
- Gradle config: Not tested — see CI job summary for actual results
- Java/Kotlin compile: Not tested — see CI job summary for actual results
- resource merge: Not tested — see CI job summary for actual results
- manifest merge: Not tested — see CI job summary for actual results
- arm64 Debug build: Not tested — see CI job summary for actual results
- native build status: Not tested — see CI job summary for actual results
- universal build: Not tested — see CI job summary for actual results

## Manual verification required
- [ ] Login — Not tested
- [ ] Messaging — Not tested
- [ ] Translation — Not tested
- [ ] Deleted Messages — Not tested
- [ ] Media — Not tested
- [ ] Push / FCM — Not tested
- [ ] Proxy / network — Not tested
- [ ] Notification — Not tested
- [ ] Multi-account — Not tested

## Review gate
Mechanical application is not semantic validation. Resolve every TODO using the official new implementation and re-weave local features. Do not revert official code, delete hooks, silence exceptions or comment out functionality to compile.
After resolving TODOs, set docs/upstream-base.json base to the target, add its commit to synced_commits and clear pending. CI rejects pending adaptations.
PR waiting for review. No auto merge, no release, no APK publication.

CI run: https://github.com/Anndy999/NixgramX/actions/runs/47292786077 (actual results in job summary).
