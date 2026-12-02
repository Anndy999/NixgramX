"""Static guards for privacy-safe FCM handling and per-account fallback."""
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MESSENGER = ROOT / "TMessagesProj/src/main/java/org/telegram/messenger"


class FcmHandlingTest(unittest.TestCase):
    def test_receiver_does_not_log_payload(self):
        receiver = (MESSENGER / "GcmPushListenerService.java").read_text(encoding="utf-8")
        self.assertNotIn('FCM received data:', receiver)

    def test_hybrid_fallback_reads_current_account_preferences(self):
        connections = (ROOT / "TMessagesProj/src/main/java/org/telegram/tgnet/ConnectionsManager.java").read_text(encoding="utf-8")
        method_start = connections.index("    public boolean isPushConnectionEnabled()")
        method_end = connections.index("\n    }", method_start) + 6
        method = connections[method_start:method_end]
        self.assertIn("MessagesController.getNotificationsSettings(currentAccount)", method)
        self.assertIn("MessagesController.getMainSettings(currentAccount)", method)
        self.assertNotIn("getGlobalNotificationsSettings", method)
        self.assertNotIn("UserConfig.selectedAccount", method)

    def test_status_hides_token_value_and_shows_hybrid_mode(self):
        settings = (ROOT / "TMessagesProj/src/main/java/tw/nekomimi/nekogram/settings/NekoGeneralSettingsActivity.java").read_text(encoding="utf-8")
        self.assertIn("FcmPushHybridEnabled", settings)
        self.assertNotIn("token.substring(0, 8)", settings)


if __name__ == "__main__":
    unittest.main()
