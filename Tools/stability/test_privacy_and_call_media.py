"""Regressions for blocked peers and the opt-in group call media stream."""

import unittest

from test_beta_ui_performance import JAVA, run_java, section


class PrivacyAndCallMediaTest(unittest.TestCase):
    def test_blocked_screen_uses_the_bar_created_for_it(self):
        source = (JAVA / 'org/telegram/ui/PrivacyUsersActivity.java').read_text()
        view = section(source, '    public View createView(', '    public void setDelegate(')
        self.assertIn('simpleActionBar.createMenu()', view)
        self.assertNotRegex(view, r'\bactionBar\.')
        settings = (JAVA / 'org/telegram/ui/PrivacySettingsActivity.java').read_text()
        callback = section(settings, '} else if (id == NotificationCenter.blockedUsersDidLoad)',
                           '} else if (id == NotificationCenter.didSetOrRemoveTwoStepPassword)')
        self.assertIn('if (listAdapter != null', callback)

        handlers = section(source, '    private void updateBlockedEmptyView()', '    private void showUnblockConfirmation(')
        handlers += section(source, '    private long getBoundPeerId(', '    private boolean showUnblockAlert(')
        run_java('''
import java.util.*;
class Probe {
    static final int TYPE_BLOCKED = 1;
    int currentType = TYPE_BLOCKED;
    List<Long> uidArray = new ArrayList<>(List.of(7L));
    record View(Object getTag) {}
    static class R { static class string { static final int Retry = 1, NoBlocked = 2; } }
    static String getString(int id) { return String.valueOf(id); }
    static class EmptyView {
        boolean clickable, progress;
        String text;
        void setClickable(boolean clickable) { this.clickable = clickable; }
        void showProgress() { progress = true; }
        void showTextView() { progress = false; }
        void setText(String text) { this.text = text; }
    }
    EmptyView emptyView;
    static class MessagesController {
        int totalBlockedCount = -1;
        boolean loadingBlockedPeers;
        Peers blockePeers = new Peers();
    }
    static class Peers extends ArrayList<Long> { int indexOfKey(long id) { return indexOf(id); } }
    MessagesController controller = new MessagesController();
    MessagesController getMessagesController() { return controller; }
''' + handlers + '''
    public static void main(String[] args) {
        Probe screen = new Probe();
        screen.updateBlockedEmptyView(); // A notification before createView.
        screen.emptyView = new EmptyView();
        screen.controller.loadingBlockedPeers = true;
        screen.updateBlockedEmptyView();
        assert screen.emptyView.progress && !screen.emptyView.clickable;
        screen.controller.loadingBlockedPeers = false;
        screen.updateBlockedEmptyView();
        assert "1".equals(screen.emptyView.text) && screen.emptyView.clickable;
        screen.controller.totalBlockedCount = 0;
        screen.updateBlockedEmptyView();
        assert "2".equals(screen.emptyView.text) && !screen.emptyView.clickable;
        View boundChat = new View(-8L);
        assert screen.getBoundPeerId(new View(null)) == 0;
        screen.controller.blockePeers.addAll(List.of(5L, -8L));
        assert screen.getBoundPeerId(boundChat) == -8;
        screen.controller.blockePeers.remove(1);
        assert screen.getBoundPeerId(boundChat) == 0;
        screen.currentType = 0;
        assert screen.getBoundPeerId(new View(7L)) == 7;
        assert screen.getBoundPeerId(new View(5L)) == 0;
    }
}
''')

    def test_bulk_unblock_loads_pages_and_only_removes_confirmed_peers(self):
        source = (JAVA / 'org/telegram/messenger/MessagesController.java').read_text()
        production = section(source, '    public void getBlockedPeers(boolean reset)',
                             '    public void deleteUserPhoto(')
        run_java('''
import java.util.*;
class Probe {
    static class Utilities { interface Callback<T> { void run(T result); } }
    static class AndroidUtilities {
        static final Queue<Runnable> delayed = new ArrayDeque<>();
        static void runOnUIThread(Runnable run) { run.run(); }
        static void runOnUIThread(Runnable run, long delay) { delayed.add(run); }
    }
    static class NekoConfig { static final Flag ignoreBlocked = new Flag(); }
    static class Flag { boolean Bool() { return false; } }
    static class TLRPC {
        static class TL_contacts_getBlocked { int offset, limit; }
        static class TL_contacts_unblock { long id; }
        static class TL_boolTrue {}
        record User(boolean deleted) {}
        record TL_peerBlocked(long peer_id) {}
        static class contacts_Blocked {
            List<User> users = List.of();
            List<Object> chats = List.of();
            List<TL_peerBlocked> blocked = new ArrayList<>();
            int count;
            contacts_Blocked(int count, long... ids) {
                this.count = count;
                for (long id : ids) blocked.add(new TL_peerBlocked(id));
            }
        }
    }
    static class MessageObject { static long getPeerId(long peerId) { return peerId; } }
    static class UserObject { static boolean isDeleted(TLRPC.User user) { return user.deleted(); } }
    static class LongSparseIntArray {
        ArrayList<Long> keys = new ArrayList<>();
        public LongSparseIntArray clone() {
            LongSparseIntArray snapshot = new LongSparseIntArray();
            snapshot.keys.addAll(keys);
            return snapshot;
        }
        int size() { return keys.size(); }
        long keyAt(int index) { return keys.get(index); }
        int indexOfKey(long id) { return keys.indexOf(id); }
        void put(long id, int value) { if (!keys.contains(id)) keys.add(id); }
        void delete(long id) { keys.remove(Long.valueOf(id)); }
        void clear() { keys.clear(); }
    }
    interface Reply { void complete(Object response, Object error); }
    record Request(Object message, Reply reply) {}
    static class Connections {
        Queue<Request> requests = new ArrayDeque<>();
        void sendRequest(Object request, Reply reply) { requests.add(new Request(request, reply)); }
        Request take() { return requests.remove(); }
    }
    static class Storage {
        void putUsersAndChats(List<?> users, List<?> chats, boolean a, boolean b) {}
    }
    static class NotificationCenter {
        static final int blockedUsersDidLoad = 1;
        void postNotificationName(int id) {}
    }
    static class UserConfig { boolean isClientActivated() { return true; } }
    final Connections connections = new Connections();
    Connections getConnectionsManager() { return connections; }
    UserConfig getUserConfig() { return new UserConfig(); }
    Storage getMessagesStorage() { return new Storage(); }
    NotificationCenter getNotificationCenter() { return new NotificationCenter(); }
    void putUsers(List<?> users, boolean cached) {}
    void putChats(List<?> chats, boolean cached) {}
    long getInputPeer(long id) { return id; }
    TLRPC.User getUser(long id) { return new TLRPC.User(id == 1); }

    LongSparseIntArray blockePeers = new LongSparseIntArray();
    int totalBlockedCount = -1;
    int blockedPeersGeneration;
    boolean loadingBlockedPeers, blockedEndReached, bulkUnblockingPeers;
    Runnable pendingBulkUnblock;
''' + production + '''
    public static void main(String[] args) {
        Probe p = new Probe();
        p.getBlockedPeers(true);
        p.unblockAllUsers(false);
        p.unblockAllUsers(true); // Duplicate confirmation while the first page loads.
        assert p.connections.requests.size() == 1;
        long[] firstPage = new long[20];
        for (int i = 0; i < 20; i++) firstPage[i] = i + 1;
        Request request = p.connections.take();
        request.reply.complete(new TLRPC.contacts_Blocked(21, firstPage), null);
        request = p.connections.take();
        assert ((TLRPC.TL_contacts_getBlocked) request.message).offset == 20;
        request.reply.complete(new TLRPC.contacts_Blocked(21, -55), null);

        request = p.connections.take();
        assert ((TLRPC.TL_contacts_unblock) request.message).id == 1;
        assert p.blockePeers.size() == 21 && p.connections.requests.isEmpty();
        request.reply.complete(new TLRPC.TL_boolTrue(), null);
        assert p.blockePeers.size() == 20 && p.totalBlockedCount == 20;
        AndroidUtilities.delayed.remove().run();
        request = p.connections.take();
        assert ((TLRPC.TL_contacts_unblock) request.message).id == 2;
        request.reply.complete(null, new Object());
        assert p.blockePeers.size() == 20 && p.connections.requests.isEmpty() && !p.bulkUnblockingPeers;
        p.unblockAllUsers(true);
        assert p.connections.requests.isEmpty() && p.blockePeers.size() == 20;

        Probe failed = new Probe();
        failed.getBlockedPeers(true);
        failed.connections.take().reply.complete(null, new Object());
        assert !failed.loadingBlockedPeers && failed.totalBlockedCount == -1;
        failed.getBlockedPeers(true);
        failed.blockedPeersGeneration++; // Account cleanup invalidates the old request.
        failed.connections.take().reply.complete(new TLRPC.contacts_Blocked(1, 1), null);
        assert failed.totalBlockedCount == -1 && failed.blockePeers.size() == 0;
    }
}
''')

    def test_media_stream_is_opt_in_for_regular_chat_group_calls(self):
        source = (JAVA / 'org/telegram/messenger/voip/VoIPService.java').read_text()
        production = section(source, '\t\tfinal boolean rtmp = isRtmpStreamCall();', '\t\tneedPlayEndSound = true;')
        rtmp = section(source, '\tprivate boolean isRtmpStreamCall()', '\tprivate RtmpStreamPlayer getRtmpStreamPlayer()')
        run_java('''
class Probe {
    static class AudioAttributes { static final int USAGE_MEDIA = 1, USAGE_VOICE_COMMUNICATION = 2; }
    static class AudioManager {
        static final int USE_DEFAULT_STREAM_TYPE = -1, STREAM_MUSIC = 3, STREAM_VOICE_CALL = 0;
    }
    static class CallAudioDevice {
        static int usage, streamType;
        static boolean muted;
        static void setPlayoutUsage(int value) { usage = value; }
        static void setPlayoutStreamType(int value) { streamType = value; }
        static void setSpeakerMute(boolean value) { muted = value; }
    }
    static class Flag { boolean enabled; boolean Bool() { return enabled; } }
    static class NekoConfig { static final Flag groupCallMediaStream = new Flag(); }
    static class Call { boolean rtmp_stream; }
    static class Group { Call call; }
    Object chat;
    Group groupCall;
    boolean groupCallMediaPlayout;
''' + rtmp + '''
    void configure() {
''' + production + '''
    }
    public static void main(String[] args) {
        Probe call = new Probe();
        call.chat = new Object();
        call.groupCall = new Group();
        call.groupCall.call = new Call();
        call.configure();
        assert !call.groupCallMediaPlayout && CallAudioDevice.streamType == AudioManager.STREAM_VOICE_CALL;
        NekoConfig.groupCallMediaStream.enabled = true;
        CallAudioDevice.muted = true;
        call.configure();
        assert call.groupCallMediaPlayout && CallAudioDevice.usage == AudioAttributes.USAGE_MEDIA;
        assert CallAudioDevice.streamType == AudioManager.STREAM_MUSIC && !CallAudioDevice.muted;
        call.groupCall.call.rtmp_stream = true;
        call.configure();
        assert !call.groupCallMediaPlayout && CallAudioDevice.streamType == AudioManager.USE_DEFAULT_STREAM_TYPE;
        call.groupCall.call.rtmp_stream = false;
        call.chat = null; // Ad hoc conference.
        call.configure();
        assert !call.groupCallMediaPlayout && CallAudioDevice.usage == AudioAttributes.USAGE_VOICE_COMMUNICATION;
        call.chat = new Object();
        call.groupCall.call = null;
        call.configure();
        assert !call.groupCallMediaPlayout;
        call.chat = null;
        call.groupCall = null; // Private call.
        call.configure();
        assert !call.groupCallMediaPlayout && CallAudioDevice.streamType == AudioManager.STREAM_VOICE_CALL;
    }
}
''')
