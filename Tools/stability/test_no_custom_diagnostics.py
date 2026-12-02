"""Guard the removed NixgramX diagnostics and startup crash dialog."""

from pathlib import Path
import unittest


JAVA = Path(__file__).resolve().parents[2] / 'TMessagesProj/src/main/java'


class NoCustomDiagnosticsTest(unittest.TestCase):
    def test_removed_activity_entries_and_crash_storage(self):
        diagnostics = JAVA / 'org/telegram/messenger/diagnostics'
        self.assertFalse(list(diagnostics.glob('*.java')))
        for relative in (
            'org/telegram/ui/LaunchActivity.java',
            'org/telegram/ui/SettingsActivity.java',
            'org/telegram/messenger/ApplicationLoader.java',
            'tw/nekomimi/nekogram/settings/NekoSettingsActivity.java',
        ):
            source = (JAVA / relative).read_text(encoding='utf-8')
            for removed in ('promptLastCrash', 'ProblemDiagnosticsActivity',
                            'NgxDiagnosticsSettingsActivity', 'Diagnostics.crash(', 'Diagnostics.show('):
                self.assertNotIn(removed, source, relative)

    def test_log_export_uses_no_custom_logcat_or_settings_link(self):
        helper = (JAVA / 'tw/nekomimi/nekogram/helpers/SettingsHelper.java').read_text(encoding='utf-8')
        profile = (JAVA / 'org/telegram/ui/ProfileActivity.java').read_text(encoding='utf-8')
        self.assertNotIn('case "send_logs"', helper)
        self.assertNotIn('new ProcessBuilder("logcat"', profile)
