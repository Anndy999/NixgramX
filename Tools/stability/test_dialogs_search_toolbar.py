"""Keep the dialogs search field and normal toolbar controls from sharing a row."""

import unittest

from test_beta_ui_performance import JAVA, run_java, section


class DialogsSearchToolbarTest(unittest.TestCase):
    def test_menu_waits_for_search_layout_to_return_to_idle(self):
        source = (JAVA / 'org/telegram/ui/DialogsActivity.java').read_text(encoding='utf-8')
        policy = section(source, '    private boolean isSearchCoveringToolbar()', '    private boolean shouldShowRootListBackButton()')
        run_java('''
class Probe {
    boolean searchIsShowed;
    float searchAnimationProgress, rightSlidingProgress;
    static class Bar {
        float getY() { return 6f; }
        int getHeight() { return 80; }
    }
    static class Animator {
        float value;
        float getFloatValue() { return value; }
    }
    Bar actionBar = new Bar();
    Animator animatorDoneButtonVisible = new Animator();
    float getRightSlidingProgress() { return rightSlidingProgress; }
''' + policy + '''
    public static void main(String[] args) {
        Probe ui = new Probe();
        assert ui.getDialogsToolbarBottom() == 86f;
        assert ui.getDialogsMenuVisibility() == 1f;
        ui.searchIsShowed = true; // Opening before the first animation frame.
        assert ui.getDialogsMenuVisibility() == 0f;
        ui.searchAnimationProgress = 0.6f;
        ui.searchIsShowed = false; // Interrupted opening, now closing.
        assert ui.getDialogsMenuVisibility() == 0f;
        ui.searchAnimationProgress = 0.01f;
        assert ui.getDialogsMenuVisibility() == 0f;
        ui.searchAnimationProgress = 0f;
        assert ui.getDialogsMenuVisibility() == 1f;
        ui.rightSlidingProgress = 1f;
        assert ui.getDialogsMenuVisibility() == 0f;
        ui.rightSlidingProgress = 0f;
        ui.animatorDoneButtonVisible.value = 1f;
        assert ui.getDialogsMenuVisibility() == 0f;
    }
}
''')

    def test_drawing_and_touch_follow_the_same_toolbar_boundary(self):
        source = (JAVA / 'org/telegram/ui/DialogsActivity.java').read_text(encoding='utf-8')
        draw = section(source, 'protected boolean drawChild(Canvas canvas, View child, long drawingTime)', 'public void drawBlurRect(')
        self.assertIn('!isSearchCoveringToolbar() && child.getY() < getDialogsToolbarBottom()', draw)
        self.assertIn('canvas.clipRect(0, getDialogsToolbarBottom(), getWidth(), getHeight())', draw)
        field = section(source, 'fragmentSearchField = new FragmentSearchField(', 'fragmentSearchField.setPadding(')
        self.assertIn('!isSearchCoveringToolbar() && touchY < getDialogsToolbarBottom()', field)
        drawers = section(source, 'private void updateDrawerButton()', 'private boolean openNavigationDrawer()')
        self.assertNotIn('optionsItem.setVisibility(', drawers)
        self.assertIn('checkUi_menuItems()', drawers)

    def test_closing_search_cancels_delayed_keyboard_focus(self):
        source = (JAVA / 'org/telegram/ui/DialogsActivity.java').read_text(encoding='utf-8')
        show = section(source, 'private void showSearch(boolean show, boolean startFromDownloads, boolean animated, boolean forceNotOnlyDialogs)', 'if (!show)')
        self.assertIn('AndroidUtilities.cancelRunOnUIThread(focusSearchField)', show)
        self.assertLess(show.index('searchIsShowed = show'), show.index('checkUi_menuItems()'))
        focus = section(source, 'private void focusExpandedSearchField()', 'private void showSearch(boolean show, boolean startFromDownloads, boolean animated, boolean forceNotOnlyDialogs)')
        self.assertIn('searchIsShowed && fragmentSearchField != null && fragmentSearchField.isAttachedToWindow()', focus)
