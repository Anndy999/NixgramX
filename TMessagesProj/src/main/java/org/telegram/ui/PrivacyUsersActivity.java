/*
 * This is the source code of Telegram for Android v. 5.x.x.
 * It is licensed under GNU GPL v. 2 or later.
 * You should have received a copy of the license in this archive (see LICENSE).
 *
 * Copyright Nikolai Kudashov, 2013-2018.
 */

package org.telegram.ui;

import static org.telegram.messenger.LocaleController.getString;

import android.annotation.SuppressLint;
import org.telegram.messenger.FileLog;
import android.content.Context;
import android.graphics.drawable.ColorDrawable;
import android.os.Bundle;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;

import androidx.annotation.Nullable;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;

import org.telegram.PhoneFormat.PhoneFormat;
import org.telegram.messenger.ChatObject;
import org.telegram.messenger.DialogObject;
import org.telegram.messenger.LocaleController;
import org.telegram.messenger.MessagesController;
import org.telegram.messenger.NotificationCenter;
import org.telegram.messenger.R;
import org.telegram.tgnet.TLRPC;
import org.telegram.ui.ActionBar.ActionBar;
import org.telegram.ui.ActionBar.AlertDialog;
import org.telegram.ui.ActionBar.BaseFragment;
import org.telegram.ui.ActionBar.SimpleActionBarMenuItem;
import org.telegram.ui.ActionBar.Theme;
import org.telegram.ui.ActionBar.ThemeBind;
import org.telegram.ui.ActionBar.ThemeDescription;
import org.telegram.ui.Cells.HeaderCell;
import org.telegram.ui.Cells.ManageChatTextCell;
import org.telegram.ui.Cells.ManageChatUserCell;
import org.telegram.ui.Cells.ShadowSectionCell;
import org.telegram.ui.Cells.TextCell;
import org.telegram.ui.Cells.TextInfoPrivacyCell;
import org.telegram.ui.Components.AlertsCreator;
import org.telegram.ui.Components.EmptyTextProgressView;
import org.telegram.ui.Components.ItemOptions;
import org.telegram.ui.Components.LayoutHelper;
import org.telegram.ui.Components.RecyclerListView;

import java.util.ArrayList;
import java.util.HashSet;

public class PrivacyUsersActivity extends BaseFragment implements NotificationCenter.NotificationCenterDelegate {

    private RecyclerListView listView;
    private LinearLayoutManager layoutManager;
    private ListAdapter listViewAdapter;
    private EmptyTextProgressView emptyView;

    private int rowCount;
    private int blockUserRow;
    private int blockUserDetailRow;
    private int usersHeaderRow;
    private int usersStartRow;
    private int usersEndRow;
    private int usersDetailRow;
    private int deleteAllRow;

    private boolean blockedUsersActivity;

    private boolean isGroup;
    private ArrayList<Long> uidArray;
    private boolean isAlwaysShare;
    public int rulesType;

    private PrivacyActivityDelegate delegate;
    
    private int currentType;
    
    public static final int TYPE_PRIVACY = 0;
    public static final int TYPE_BLOCKED = 1;
    public static final int TYPE_FILTER = 2;

    private static final int unblockAll = 100;
    private static final int unblockDeleted =  101;

    public interface PrivacyActivityDelegate {
        void didUpdateUserList(ArrayList<Long> ids, boolean added);
    }

    public PrivacyUsersActivity() {
        super();
        currentType = TYPE_BLOCKED;
        blockedUsersActivity = true;
    }

    public PrivacyUsersActivity loadBlocked() {
        getMessagesController().getBlockedPeers(true);
        return this;
    }

    public PrivacyUsersActivity(int type, ArrayList<Long> users, boolean group, boolean always) {
        super();
        uidArray = users == null ? new ArrayList<>() : users;
        isAlwaysShare = always;
        isGroup = group;
        blockedUsersActivity = false;
        currentType = type;
    }

    @Override
    public boolean onFragmentCreate() {
        super.onFragmentCreate();
        NotificationCenter.getInstance(currentAccount).addWeakObserver(this, NotificationCenter.updateInterfaces);
        if (currentType == TYPE_BLOCKED) {
            NotificationCenter.getInstance(currentAccount).addWeakObserver(this, NotificationCenter.blockedUsersDidLoad);
            if (getMessagesController().totalBlockedCount < 0) {
                getMessagesController().getBlockedPeers(true);
            }
        }
        return true;
    }

    @Override
    public void onFragmentDestroy() {
        super.onFragmentDestroy();
        NotificationCenter.getInstance(currentAccount).removeObserver(this, NotificationCenter.updateInterfaces);
        if (currentType == TYPE_BLOCKED) {
            NotificationCenter.getInstance(currentAccount).removeObserver(this, NotificationCenter.blockedUsersDidLoad);
        }
    }

    @Override
    protected boolean useSimpleActionBar() {
        return true;
    }

    @Override
    public View createView(Context context) {
        setHasOwnBackground(true);
        simpleActionBar.setBackButtonImage(R.drawable.ic_ab_back);
        if (currentType == TYPE_BLOCKED) {
            simpleActionBar.setTitle(LocaleController.getString(R.string.BlockedUsers));
        } else if (currentType == TYPE_FILTER) {
            if (isAlwaysShare) {
                simpleActionBar.setTitle(LocaleController.getString(R.string.FilterAlwaysShow));
            } else {
                simpleActionBar.setTitle(LocaleController.getString(R.string.FilterNeverShow));
            }
        } else {
            if (isGroup) {
                if (isAlwaysShare) {
                    simpleActionBar.setTitle(LocaleController.getString(R.string.AlwaysAllow));
                } else {
                    simpleActionBar.setTitle(LocaleController.getString(R.string.NeverAllow));
                }
            } else {
                if (isAlwaysShare) {
                    simpleActionBar.setTitle(LocaleController.getString(R.string.AlwaysShareWithTitle));
                } else {
                    simpleActionBar.setTitle(LocaleController.getString(R.string.NeverShareWithTitle));
                }
            }
        }
        simpleActionBar.setActionBarMenuOnItemClick(new ActionBar.ActionBarMenuOnItemClick() {
            @Override
            public void onItemClick(int id) {
                if (id == -1) {
                    finishFragment();
                } else if (id == unblockAll || id == unblockDeleted) {
                    showUnblockConfirmation(id == unblockDeleted);
                }
            }
        });

        if (blockedUsersActivity) {
            SimpleActionBarMenuItem otherItem = simpleActionBar.createMenu().addItem(0, R.drawable.ic_ab_other);
            otherItem.setContentDescription(getString(R.string.AccDescrMoreOptions));
            otherItem.addSubItem(unblockAll, getString(R.string.UnblockAll));
            otherItem.addSubItem(unblockDeleted, getString(R.string.UnblockDeleted));
        }

        fragmentView = new FrameLayout(context);
        FrameLayout frameLayout = (FrameLayout) fragmentView;

        emptyView = new EmptyTextProgressView(context);
        emptyView.setText(getString(currentType == TYPE_BLOCKED ? R.string.NoBlocked : R.string.NoContacts));

        listView = new RecyclerListView(context);
        listView.setSections();
        listView.setItemSelectorColorProvider(position -> {
            if (position == deleteAllRow) {
                return Theme.multAlpha(Theme.getColor(Theme.key_text_RedRegular), .12f);
            }
            return null;
        });
        listView.setSectionsDrawBackground(true);
        listView.setEmptyView(emptyView);
        listView.setLayoutManager(layoutManager = new LinearLayoutManager(context, LinearLayoutManager.VERTICAL, false));
        listView.setVerticalScrollBarEnabled(false);
        listView.setAdapter(listViewAdapter = new ListAdapter(context));
        listView.setVerticalScrollbarPosition(LocaleController.isRTL ? RecyclerListView.SCROLLBAR_POSITION_LEFT : RecyclerListView.SCROLLBAR_POSITION_RIGHT);
        frameLayout.addView(listView, LayoutHelper.createFrame(LayoutHelper.MATCH_PARENT, LayoutHelper.MATCH_PARENT));
        frameLayout.addView(emptyView, LayoutHelper.createFrame(LayoutHelper.MATCH_PARENT, LayoutHelper.MATCH_PARENT));

        listView.setOnItemClickListener((view, position) -> {
            if (position < 0 || position >= rowCount || getParentActivity() == null) {
                return;
            }
            if (position == deleteAllRow) {
                AlertDialog alert = AlertsCreator.createSimpleAlert(getContext(),
                        getString(R.string.NotificationsDeleteAllExceptionTitle), getString(R.string.NotificationsDeleteAllExceptionAlert), getString(R.string.Delete), () -> {
                            uidArray.clear();
                            updateRows();
                            finishFragment();
                            if (delegate != null) {
                                delegate.didUpdateUserList(uidArray, true);
                            }
                        }, null).create();
                alert.show();
                alert.redPositive();
            } else if (position == blockUserRow) {
                if (currentType == TYPE_BLOCKED) {
                    presentFragment(new DialogOrContactPickerActivity());
                } else {
                    Bundle args = new Bundle();
                    args.putBoolean(isAlwaysShare ? "isAlwaysShare" : "isNeverShare", true);
                    if (isGroup) {
                        args.putInt("chatAddType", 1);
                    } else if (currentType == TYPE_FILTER) {
                        args.putInt("chatAddType", 2);
                    }
                    if (isAlwaysShare && rulesType == PrivacyControlActivity.PRIVACY_RULES_TYPE_INVITE) {
                        args.putBoolean("allowPremium", true);
                    } else if (rulesType == PrivacyControlActivity.PRIVACY_RULES_TYPE_GIFTS) {
                        args.putBoolean("allowMiniapps", true);
                    }
                    GroupCreateActivity fragment = new GroupCreateActivity(args);
                    fragment.setDelegate((premium, miniapps, ids) -> {
                        for (Long id1 : ids) {
                            if (uidArray.contains(id1)) {
                                continue;
                            }
                            uidArray.add(id1);
                        }
                        updateRows();
                        if (delegate != null) {
                            delegate.didUpdateUserList(uidArray, true);
                        }
                    });
                    presentFragment(fragment);
                }
            } else if (position >= usersStartRow && position < usersEndRow) {
                long uid = getBoundPeerId(view);
                if (uid == 0) {
                    return;
                }
                Bundle args = new Bundle();
                if (DialogObject.isUserDialog(uid)) {
                    args.putLong("user_id", uid);
                } else {
                    args.putLong("chat_id", -uid);
                }
                presentFragment(new ProfileActivity(args));
            }
        });

        listView.setOnItemLongClickListener((view, position) -> {
            if (position >= usersStartRow && position < usersEndRow) {
                return showUnblockAlert(getBoundPeerId(view), view);
            }
            return false;
        });

        if (currentType == TYPE_BLOCKED) {
            emptyView.setOnTouchListener(null);
            emptyView.setOnClickListener(v -> {
                getMessagesController().getBlockedPeers(true);
                updateBlockedEmptyView();
            });
            listView.setOnScrollListener(new RecyclerView.OnScrollListener() {
                @Override
                public void onScrolled(RecyclerView recyclerView, int dx, int dy) {
                    if (getMessagesController().blockedEndReached) {
                        return;
                    }
                    RecyclerView.Adapter<?> adapter = recyclerView.getAdapter();
                    int lastVisible = layoutManager.findLastVisibleItemPosition();
                    if (adapter != null && lastVisible != RecyclerView.NO_POSITION && lastVisible >= adapter.getItemCount() - 10) {
                        getMessagesController().getBlockedPeers(false);
                    }
                }
            });

            updateBlockedEmptyView();
        }

        updateRows();
        return fragmentView;
    }

    public void setDelegate(PrivacyActivityDelegate privacyActivityDelegate) {
        delegate = privacyActivityDelegate;
    }

    private void updateBlockedEmptyView() {
        if (emptyView == null) {
            return;
        }
        MessagesController controller = getMessagesController();
        boolean waitingForFirstPage = controller.totalBlockedCount < 0;
        boolean canRetry = waitingForFirstPage && !controller.loadingBlockedPeers;
        emptyView.setClickable(canRetry);
        if (waitingForFirstPage && controller.loadingBlockedPeers) {
            emptyView.showProgress();
        } else {
            emptyView.setText(getString(canRetry ? R.string.Retry : R.string.NoBlocked));
            emptyView.showTextView();
        }
    }

    private void showUnblockConfirmation(boolean onlyDeletedUsers) {
        if (getParentActivity() == null) {
            return;
        }
        AlertDialog.Builder builder = new AlertDialog.Builder(getParentActivity());
        int action = onlyDeletedUsers ? R.string.UnblockDeleted : R.string.UnblockAll;
        builder.setTitle(getString(action));
        if (getMessagesController().totalBlockedCount == 0) {
            builder.setMessage(getString(R.string.BlockedListEmpty));
            builder.setPositiveButton(getString(R.string.OK), null);
        } else {
            builder.setMessage(getString(onlyDeletedUsers ? R.string.UnblockDeletedWarn : R.string.UnblockAllWarn));
            builder.setPositiveButton(getString(action), (dialog, which) -> getMessagesController().unblockAllUsers(onlyDeletedUsers));
            builder.setNegativeButton(getString(R.string.Cancel), null);
        }
        showDialog(builder.create());
    }

    // A click can be dispatched after a refresh has moved or removed the bound row.
    private long getBoundPeerId(View view) {
        if (!(view.getTag() instanceof Long uid) || uid == 0) {
            return 0;
        }
        boolean stillListed = currentType == TYPE_BLOCKED
                ? getMessagesController().blockePeers.indexOfKey(uid) >= 0
                : uidArray.contains(uid);
        return stillListed ? uid : 0;
    }

    private boolean showUnblockAlert(long uid, View view) {
        if (uid == 0 || getParentActivity() == null) {
            return false;
        }
        ItemOptions.makeOptions(this, view)
            .setScrimViewBackground(new ColorDrawable(Theme.getColor(Theme.key_windowBackgroundWhite)))
            .addIf(currentType == TYPE_BLOCKED, 0, getString(R.string.Unblock), () -> getMessagesController().unblockPeer(uid))
            .addIf(currentType != TYPE_BLOCKED, currentType == TYPE_PRIVACY ? R.drawable.msg_user_remove : 0, getString(R.string.Remove), true, () -> {
                uidArray.remove(Long.valueOf(uid));
                updateRows();
                if (delegate != null) {
                    delegate.didUpdateUserList(uidArray, false);
                }
                if (uidArray.isEmpty()) {
                    finishFragment();
                }
            })
            .setMinWidth(190)
            .show();
        return true;
    }

    private void updateRows() {
        rowCount = 0;
        blockUserRow = -1;
        usersHeaderRow = -1;
        usersStartRow = -1;
        usersEndRow = -1;
        usersDetailRow = -1;
        blockUserDetailRow = -1;
        deleteAllRow = -1;
        if (!blockedUsersActivity || getMessagesController().totalBlockedCount >= 0) {
            blockUserRow = rowCount++;
            if (currentType == TYPE_BLOCKED) {
                blockUserDetailRow = rowCount++;
            }

            int count;
            if (currentType == TYPE_BLOCKED) {
                count = getMessagesController().blockePeers.size();
            } else {
                count = uidArray.size();
            }
            if (count != 0) {
                if (currentType == TYPE_BLOCKED) {
                    usersHeaderRow = rowCount++;
                }
                usersStartRow = rowCount;
                rowCount += count;
                usersEndRow = rowCount;
                usersDetailRow = rowCount++;
                if (currentType != TYPE_BLOCKED) {
                    deleteAllRow = rowCount++;
                }
            }


        }
        if (listViewAdapter != null) {
            listViewAdapter.notifyDataSetChanged();
        }
    }

    @Override
    public void didReceivedNotification(int id, int account, Object... args) {
        if (id == NotificationCenter.updateInterfaces) {
            int mask = (Integer) args[0];
            if ((mask & MessagesController.UPDATE_MASK_AVATAR) != 0 || (mask & MessagesController.UPDATE_MASK_NAME) != 0) {
                updateVisibleRows(mask);
            }
        } else if (id == NotificationCenter.blockedUsersDidLoad) {
            updateBlockedEmptyView();
            updateRows();
        }
    }

    private void updateVisibleRows(int mask) {
        if (listView == null) {
            return;
        }
        int count = listView.getChildCount();
        for (int a = 0; a < count; a++) {
            View child = listView.getChildAt(a);
            if (child instanceof ManageChatUserCell) {
                ((ManageChatUserCell) child).update(mask);
            }
        }
    }

    private class ListAdapter extends RecyclerListView.SelectionAdapter {

        private Context mContext;

        public ListAdapter(Context context) {
            mContext = context;
        }

        @Override
        public int getItemCount() {
            return rowCount;
        }

        @Override
        public boolean isEnabled(RecyclerView.ViewHolder holder) {
            int viewType = holder.getItemViewType();
            return viewType == 0 || viewType == 2 || viewType == 4;
        }

        @Override
        public RecyclerView.ViewHolder onCreateViewHolder(ViewGroup parent, int viewType) {
            View view;
            switch (viewType) {
                case 0:
                    view = new ManageChatUserCell(mContext, 7, 6, true);
                    ((ManageChatUserCell) view).setDelegate((cell, click) -> {
                        if (click) {
                            return showUnblockAlert(getBoundPeerId(cell), cell);
                        }
                        return true;
                    });
                    break;
                case 1:
                    view = new TextInfoPrivacyCell(mContext);
                    break;
                case 2:
                    view = new ManageChatTextCell(mContext);
                    break;
                case 3:
                default:
                    HeaderCell headerCell = new HeaderCell(mContext, Theme.key_windowBackgroundWhiteBlueHeader, 21, 11, false);
                    headerCell.setHeight(43);
                    view = headerCell;
                    break;
                case 4:
                    TextCell textCell = new TextCell(parent.getContext());
                    textCell.setText(getString(R.string.NotificationsDeleteAllException), false);
                    textCell.setColors(-1, Theme.key_text_RedRegular);
                    view = textCell;
                    break;
            }
            return new RecyclerListView.Holder(view);
        }

        @Override
        public void onBindViewHolder(RecyclerView.ViewHolder holder, int position) {
            switch (holder.getItemViewType()) {
                case 0:
                    ManageChatUserCell userCell = (ManageChatUserCell) holder.itemView;
                    int index = position - usersStartRow;
                    boolean blocked = currentType == TYPE_BLOCKED;
                    int size = blocked ? getMessagesController().blockePeers.size() : uidArray.size();
                    if (usersStartRow < 0 || index < 0 || index >= size) {
                        userCell.setTag(null);
                        userCell.setData(null, null, null, false);
                        break;
                    }
                    long uid = blocked ? getMessagesController().blockePeers.keyAt(index) : uidArray.get(index);
                    userCell.setTag(uid);
                    if (uid > 0) {
                        TLRPC.User user = getMessagesController().getUser(uid);
                        if (user != null) {
                            String number;
                            if (user.bot) {
                                number = getString(R.string.Bot).substring(0, 1).toUpperCase() + getString(R.string.Bot).substring(1);
                            } else if (user.phone != null && user.phone.length() != 0) {
                                number = PhoneFormat.getInstance().format("+" + user.phone);
                            } else {
                                number = getString(R.string.NumberUnknown);
                            }
                            userCell.setData(user, null, number, position != usersEndRow - 1);
                        } else {
                            userCell.setData(null, null, null, false);
                        }
                    } else {
                        TLRPC.Chat chat = getMessagesController().getChat(-uid);
                        if (chat != null) {
                            String subtitle;
                            if (chat.participants_count != 0) {
                                subtitle = LocaleController.formatPluralString("Members", chat.participants_count);
                            } else if (chat.has_geo) {
                                subtitle = getString(R.string.MegaLocation);
                            } else if (!ChatObject.isPublic(chat)) {
                                subtitle = getString(R.string.MegaPrivate);
                            } else {
                                subtitle = getString(R.string.MegaPublic);
                            }
                            userCell.setData(chat, null, subtitle, position != usersEndRow - 1);
                        } else {
                            userCell.setData(null, null, null, false);
                        }
                    }
                    break;
                case 1:
                    TextInfoPrivacyCell privacyCell = (TextInfoPrivacyCell) holder.itemView;
                    if (position == blockUserDetailRow) {
                        if (currentType == TYPE_BLOCKED) {
                            privacyCell.setFixedSize(0);
                            privacyCell.setText(getString(R.string.BlockedUsersInfo));
                        } else {
                            privacyCell.setFixedSize(8);
                            privacyCell.setText(null);
                        }
                    } else if (position == usersDetailRow) {
                        privacyCell.setFixedSize(12);
                        privacyCell.setText("");
                    }
                    break;
                case 2:
                    ManageChatTextCell actionCell = (ManageChatTextCell) holder.itemView;
                    actionCell.setColors(Theme.key_windowBackgroundWhiteBlueIcon, Theme.key_windowBackgroundWhiteBlueButton);
                    if (currentType == TYPE_BLOCKED) {
                        actionCell.setText(getString(R.string.BlockUser), null, R.drawable.msg_contact_add, false);
                    } else {
                        actionCell.setText(getString(R.string.PrivacyAddAnException), null, R.drawable.msg_contact_add, uidArray.size() > 0);
                    }
                    break;
                case 3:
                    HeaderCell headerCell = (HeaderCell) holder.itemView;
                    if (position == usersHeaderRow) {
                        if (currentType == TYPE_BLOCKED) {
                            headerCell.setText(LocaleController.formatPluralString("BlockedUsersCount", getMessagesController().totalBlockedCount));
                        } else {
                            headerCell.setText(getString(R.string.PrivacyExceptions));
                        }
                    }
                    break;
            }
        }

        @Override
        public int getItemViewType(int position) {
            if (position == deleteAllRow) {
                return 4;
            } else if (position == usersHeaderRow) {
                return 3;
            } else if (position == blockUserRow) {
                return 2;
            } else if (position == blockUserDetailRow || position == usersDetailRow) {
                return 1;
            } else {
                return 0;
            }
        }
    }

    @Override
    public ArrayList<ThemeDescription> getThemeDescriptions() {
        ArrayList<ThemeDescription> themeDescriptions = new ArrayList<>();

        ThemeDescription.ThemeDescriptionDelegate cellDelegate = this::cellDelegateThemeColors;



        themeDescriptions.add(new ThemeDescription(listView, ThemeDescription.FLAG_CELLBACKGROUNDCOLOR, new Class[]{ManageChatUserCell.class, ManageChatTextCell.class, HeaderCell.class}, null, null, null, Theme.key_windowBackgroundWhite));

//        themeDescriptions.add(new ThemeDescription(actionBar, ThemeDescription.FLAG_BACKGROUND, null, null, null, null, Theme.key_actionBarDefault));


        themeDescriptions.add(new ThemeDescription(emptyView, ThemeDescription.FLAG_TEXTCOLOR, null, null, null, null, Theme.key_emptyListPlaceholder));
        themeDescriptions.add(new ThemeDescription(emptyView, ThemeDescription.FLAG_PROGRESSBAR, null, null, null, null, Theme.key_progressCircle));


        themeDescriptions.add(new ThemeDescription(listView, 0, new Class[]{ManageChatUserCell.class}, new String[]{"statusColor"}, null, null, cellDelegate, Theme.key_windowBackgroundWhiteGrayText));
        themeDescriptions.add(new ThemeDescription(listView, 0, new Class[]{ManageChatUserCell.class}, new String[]{"statusOnlineColor"}, null, null, cellDelegate, Theme.key_windowBackgroundWhiteBlueText));



        return themeDescriptions;
    }

    @Nullable
    @Override
    protected RecyclerListView getListViewForSimpleGlass() {
        return listView;
    }

    @Override
    public boolean isSupportEdgeToEdge() {
        return true;
    }

    @Override
    public void onThemeColorsChanged() {
        try {
            if (emptyView != null) {
                emptyView.setProgressBarColor(Theme.getColor(Theme.key_progressCircle));
            }
        } catch (Exception e) {
            FileLog.e(e);
        }
        try {
            super.onThemeColorsChanged();
            cellDelegateThemeColors();

        } catch (Exception e) {
            FileLog.e(e);
        }
    }

    private void cellDelegateThemeColors() {
    }

    /** theme editor: colors this page shows (former ThemeDescription keys) */
    @Override
    public void addThemeColorKeys(HashSet<Integer> keys) {
        super.addThemeColorKeys(keys);
        keys.add(Theme.key_windowBackgroundWhiteBlueIcon);
        keys.add(Theme.key_windowBackgroundWhiteBlueButton);
        keys.add(Theme.key_windowBackgroundWhiteGrayIcon);
        keys.add(Theme.key_windowBackgroundWhiteBlackText);
        keys.add(Theme.key_windowBackgroundWhiteBlueHeader);
        keys.add(Theme.key_avatar_backgroundPink);
        keys.add(Theme.key_avatar_backgroundBlue);
        keys.add(Theme.key_avatar_backgroundCyan);
        keys.add(Theme.key_avatar_backgroundGreen);
        keys.add(Theme.key_avatar_backgroundViolet);
        keys.add(Theme.key_avatar_backgroundOrange);
        keys.add(Theme.key_avatar_backgroundRed);
        keys.add(Theme.key_avatar_text);
        keys.add(Theme.key_windowBackgroundGrayShadow);
        keys.add(Theme.key_listSelector);
        keys.add(Theme.key_actionBarDefaultSelector);
        keys.add(Theme.key_actionBarDefaultTitle);
        keys.add(Theme.key_actionBarDefaultIcon);
        keys.add(Theme.key_actionBarDefault);
    }
}
