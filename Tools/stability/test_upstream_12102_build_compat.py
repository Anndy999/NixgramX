"""Static guards for Telegram 12.10.2 build-system and proxy API adaptation."""
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


class Upstream12102BuildCompatTest(unittest.TestCase):
    def test_proxy_info_uses_proxy_settings_api(self):
        shared = (ROOT / "TMessagesProj/src/main/java/org/telegram/messenger/SharedConfig.java").read_text(encoding="utf-8")
        proxy_util = (ROOT / "TMessagesProj/src/main/java/tw/nekomimi/nekogram/utils/ProxyUtil.kt").read_text(encoding="utf-8")

        self.assertIn("ProxySettings.fromUri(Uri.parse(url))", shared)
        self.assertIn("ConnectionsManager.setProxySettings(true, finalInfo.settings)", shared)
        self.assertNotIn("finalInfo.address", shared)
        self.assertNotIn("finalInfo.username", shared)
        self.assertIn("it.settings.address", proxy_util)
        self.assertNotIn("{ it.address }", proxy_util)

    def test_media3_resolves_to_the_official_included_build(self):
        settings = (ROOT / "settings.gradle").read_text(encoding="utf-8")
        app = (ROOT / "TMessagesProj/build.gradle").read_text(encoding="utf-8")
        self.assertIn("includeBuild('TMessagesProj_Modules/media/build-logic-settings')", settings)
        self.assertIn("includeMedia3.execute(media3Dir)", settings)
        self.assertIn('api "androidx.media3:media3-exoplayer:$media3Version"', app)
        self.assertNotIn('media3:media-lib-exoplayer', app)

    def test_upstream_app_plugin_preserves_fork_apk_versions(self):
        plugin = (ROOT / 'buildSrc/src/main/kotlin/org/telegram/plugin/TelegramBuildAppPlugin.kt').read_text(encoding='utf-8')
        app = (ROOT / 'TMessagesProj/build.gradle').read_text(encoding='utf-8')
        self.assertIn('GenerateStringResourceIdsAssetTask', plugin)
        self.assertNotIn('variant.productFlavors', plugin)
        self.assertNotIn('output.versionCode.set', plugin)
        self.assertIn('versionCode verCode', app)

    def test_conflict_adaptations_keep_valid_control_flow(self):
        emoji = (ROOT / "TMessagesProj/src/main/java/org/telegram/messenger/Emoji.java").read_text(encoding="utf-8")
        launch = (ROOT / "TMessagesProj/src/main/java/org/telegram/ui/LaunchActivity.java").read_text(encoding="utf-8")

        self.assertIn("} else {\n                    try {\n                        final EmojiPack emojiPack", emoji)
        self.assertNotIn("} else try {", emoji)
        self.assertIn("ConnectionsManager.setProxySettings(false, null);*/", launch)

    def test_nix_video_player_egl_extension_keeps_android_import(self):
        video_player = (ROOT / "TMessagesProj/src/main/java/org/telegram/ui/Components/VideoPlayer.java").read_text(encoding="utf-8")

        self.assertIn("import android.opengl.EGLContext;", video_player)
        self.assertIn("private EGLContext eglParentContext;", video_player)
        self.assertIn("public void setEGLContext(EGLContext ctx)", video_player)

    def test_nix_call_sites_use_telegram_12102_apis(self):
        source_root = ROOT / "TMessagesProj/src/main/java/tw/nekomimi/nekogram"
        nix_sources = "\n".join(path.read_text(encoding="utf-8") for path in source_root.rglob("*.java"))

        self.assertNotIn('new RLottieDrawable(R.raw.sun, String.valueOf(R.raw.sun),', nix_sources)
        self.assertNotIn('new RLottieDrawable(R.raw.qr_matrix, "qr_matrix",', nix_sources)
        self.assertNotIn('? "caption_hide" : "name_hide", dp(24), dp(24)', nix_sources)
        self.assertNotIn('checkProxy("ping.neko",', nix_sources)
        self.assertIn('ProxySettings.builder()', nix_sources)
        self.assertIn('checkProxy(pingSettings,', nix_sources)

    def test_ci_installs_the_sdks_for_the_app_and_included_build(self):
        for workflow in (ROOT / ".github/workflows").glob("*.yml"):
            contents = workflow.read_text(encoding="utf-8")
            if "platforms;android-37.0" in contents:
                self.assertIn("platforms;android-35", contents, workflow.name)

    def test_known_agp_931_lint_crash_is_scoped_out(self):
        root_build = (ROOT / "build.gradle").read_text(encoding="utf-8")
        gradle_properties = (ROOT / "gradle.properties").read_text(encoding="utf-8")

        self.assertIn("if (project.path == ':TMessagesProj')", root_build)
        self.assertIn("disable 'ThreadConstraint'", root_build)
        self.assertIn("systemProp.idea.max.intellisense.filesize=4096", gradle_properties)


if __name__ == "__main__":
    unittest.main()
