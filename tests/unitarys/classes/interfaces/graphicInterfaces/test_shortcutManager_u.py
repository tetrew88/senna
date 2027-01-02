"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.interfaces.graphicInterfaces.shortcutManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testShortcuts import *

class Test_shortcutManager_u(ShortcutsTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ShortcutManager

            heritage:
                ShortcutsTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                add
                add refused
                full bar
                remove
                move
                damaged record
                storage which can not be written
                event text
    """

    coreClass = ShortcutManager

    def setUp(self):
        ShortcutsTests.setUp(self)
        self.instance = self.manager

    def test_creation(self):
        assert (self.instance.managerIsOpen, self.instance.isConform, self.instance.get_shortcuts("tetrew")) == (True, True, [])
        # without storage, there is nothing
        closed = ShortcutManager(readOnly=False)
        assert (closed.get_shortcuts("tetrew"), closed.get_shortcut("a"), closed.add_shortcut(self.create_shortcut("a"))) == ([], None, False)

    def test_add(self):
        for name in ["music", "radio"]:
            assert self.instance.add_shortcut(self.create_shortcut(name)) == True
        assert self.instance.add_shortcut(self.create_shortcut("music", "lea")) == True
        assert (self.get_titles(), self.get_titles("lea")) == (["music", "radio"], ["music"])
        assert [shortcut.shortcutPosition for shortcut in self.instance.get_shortcuts("tetrew")] == [0, 1]
        assert self.get_events_names() == ["ShortcutRegistered"] * 3

    def test_add_refused(self):
        broken = self.create_shortcut("a")
        broken._shortcutKind = "bad"
        for value in [None, broken, self.create_shortcut(""), self.create_shortcut("a", ""), self.create_shortcut("a", shortcutTarget=""), self.create_shortcut("a", readOnly=True)]:
            self.receivedEvents.clear()
            assert self.instance.add_shortcut(value) == False
            assert [(type(event).__name__, event.subEvent) for event in self.receivedEvents] == [("FailedRegisterShortcut", SHORTCUT_NOT_CONFORM)]

        self.receivedEvents.clear()
        assert self.instance.add_shortcut(self.create_shortcut("a")) == True
        assert self.instance.add_shortcut(self.create_shortcut("a")) == False
        assert self.get_events_names() == ["ShortcutRegistered", "ShortcutAlreadyExists"]

        self.instance.lock()
        assert self.instance.add_shortcut(self.create_shortcut("b")) == self.instance.remove_shortcut("a") == self.instance.move_shortcuts("tetrew", []) == False

    def test_full_bar(self):
        for index in range(MAX_SHORTCUTS):
            assert self.instance.add_shortcut(self.create_shortcut(str(index))) == True
        assert self.instance.add_shortcut(self.create_shortcut("more")) == False
        assert self.receivedEvents[-1].subEvent == SHORTCUT_TOO_MANY
        # the bar of another user has its own places
        assert self.instance.add_shortcut(self.create_shortcut("more", "lea")) == True

    def test_remove(self):
        shortcut = self.create_shortcut("music")
        assert self.instance.add_shortcut(shortcut) == True
        assert self.instance.get_shortcut(shortcut.uuid) == shortcut
        assert (self.instance.remove_shortcut(shortcut.uuid), self.instance.remove_shortcut(shortcut.uuid)) == (True, False)
        assert self.get_events_names() == ["ShortcutRegistered", "ShortcutUnregistered", "ShortcutNotFound"]
        assert self.instance.take_shortcut({"elements": []}, "unknown") == False

    def test_move(self):
        for name in "abc":
            self.instance.add_shortcut(self.create_shortcut(name))
        uuids = [shortcut.uuid for shortcut in self.instance.get_shortcuts("tetrew")]
        self.receivedEvents.clear()
        assert self.instance.move_shortcuts("tetrew", [uuids[1], uuids[0], uuids[2]]) == True
        assert self.get_titles() == ["b", "a", "c"]
        assert self.get_events_names() == ["ShortcutMoved", "ShortcutMoved"]

        self.receivedEvents.clear()
        for value in [None, [], uuids[:2], uuids + ["other"], [1, 2, 3], [uuids[0]] * 3]:
            assert self.instance.move_shortcuts("tetrew", value) == False
        assert set(self.get_events_names()) == {"FailedMoveShortcut"}
        assert self.instance.put_order({"elements": []}, "tetrew", uuids) == False

    def test_damaged_record(self):
        assert ShortcutManager.build_shortcut({"uuid": "a", "shortcutData": {}}) is None
        assert self.instance._elementStorage.change_data(lambda data: data["elements"].append({"uuid": "a", "shortcutData": {"className": "File"}}) is None) == True
        self.instance.add_shortcut(self.create_shortcut("music"))
        assert self.get_titles() == ["music"]

    def test_storage_not_written(self):
        shortcut = self.create_shortcut("a")
        assert self.instance.add_shortcut(shortcut) == True
        self.receivedEvents.clear()
        with mock.patch.object(type(self.instance._elementStorage), "change_data", return_value=False):
            assert self.instance.add_shortcut(self.create_shortcut("b")) == self.instance.remove_shortcut(shortcut.uuid) == self.instance.move_shortcuts("tetrew", [shortcut.uuid]) == False
        assert {event.subEvent for event in self.receivedEvents} == {SHORTCUT_NOT_SAVED}
        assert self.get_events_names() == ["FailedRegisterShortcut", "FailedUnregisterShortcut", "FailedMoveShortcut"]

        with mock.patch.object(type(self.instance._elementStorage), "read_elements", return_value=None):
            assert (self.instance.get_shortcuts("tetrew"), self.instance.get_shortcut(shortcut.uuid)) == ([], None)

    def test_event_text(self):
        self.instance.add_shortcut(self.create_shortcut("music"))
        assert self.instance.get_event_text(self.receivedEvents[0]) == f"{self.receivedEvents[0].event}: music"
        self.instance.add_shortcut(self.create_shortcut("radio", readOnly=True))
        assert self.instance.get_event_text(self.receivedEvents[1]).endswith(f"radio ({SHORTCUT_NOT_CONFORM})")
        self.instance.remove_shortcut("unknown")
        assert self.instance.get_event_text(self.receivedEvents[2]) != ""
