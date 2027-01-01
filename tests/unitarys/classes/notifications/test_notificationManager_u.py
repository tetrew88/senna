"""extra import"""
import time
import unittest
from unittest import mock

"""core imports"""
from classes.notifications.notificationManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testNotifications import *

class Test_notificationManager_u(NotificationsTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the NotificationManager

            heritage:
                NotificationsTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                send
                send refused
                same message again
                maximum number
                expired notification
                damaged record
                read
                read refused
                remove
                storage which can not be written
                storage which can not be read
                storage without version
                event text
    """

    coreClass = NotificationManager

    def setUp(self):
        NotificationsTests.setUp(self)
        self.instance = self.manager

    def test_creation(self):
        assert (self.instance.managerName, self.instance.managerIsOpen, self.instance.notificationsCount, self.instance.isConform) == ("notifications", True, 0, True)
        assert "notificationsCount: 0" in str(self.instance)

        with self.assertRaises(PermissionError):
            self.instance.notificationsCount = 1
        with self.assertRaises(TypeError):
            NotificationManager(managerName=1)

        self.instance._managerName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT

        # without storage, there is nothing
        assert NotificationManager(readOnly=False).get_notifications() == []

    def test_send(self):
        assert self.instance.notify("first") == self.instance.notify("second", "text", "error", "house", 3600) == True
        assert self.get_events_names() == ["NotificationSent", "NotificationSent"]
        assert self.get_titles(self.instance.get_notifications()) == ["second", "first"]

        notification = self.instance.get_notifications()[0]
        assert (notification.notificationText, notification.notificationLevel, notification.notificationSender, notification.timeToLive, notification.notificationCount) == ("text", "error", "house", 3600, 1)
        assert self.instance.get_notification(notification.uuid) is notification
        assert self.instance.get_notification("unknown") is None

    def test_send_refused(self):
        notification = Notification(notificationTitle="a", readOnly=False)
        broken = Notification(notificationTitle="a", readOnly=False)
        broken._notificationLevel = "bad"

        for value, reason in [(None, "notification not conform"), (broken, "notification not conform"), (Notification(readOnly=False), "no title"), (Notification(notificationTitle="a"), "notification locked")]:
            self.receivedEvents.clear()
            assert self.instance.send_notification(value) == False
            assert ([type(event).__name__ for event in self.receivedEvents], self.receivedEvents[0].subEvent) == (["FailedSendNotification"], reason)

        assert self.instance.notify("two\nlines") == self.instance.notify("a", level="bad") == False
        self.receivedEvents.clear()

        assert self.instance.send_notification(notification) == True
        assert self.instance.send_notification(notification) == False
        assert self.get_events_names() == ["NotificationSent", "NotificationAlreadyExists"]
        assert self.instance.notificationsCount == notification.notificationCount == 1

        closed = NotificationManager(readOnly=False)
        closed.on_event = self.receivedEvents.append
        assert closed.notify("a") == NotificationManager().notify("a") == False
        assert self.receivedEvents[0].subEvent == "storage not ready"

    def test_same_message(self):
        for index in range(3):
            assert self.instance.notify("motion", "corridor") == True
            assert self.instance.notify(f"other {index}") == True

        assert self.get_titles(self.instance.get_notifications()) == ["other 2", "motion", "other 1", "other 0"]
        assert self.instance.get_notifications()[1].notificationCount == 3
        assert self.get_events_names().count("NotificationRepeated") == 2

        # already read: the new one is another notification
        assert self.instance.read_notifications("tetrew") == 4
        assert self.instance.notify("motion", "corridor") == True
        assert [(notification.notificationTitle, notification.notificationCount) for notification in self.instance.get_unread_notifications("tetrew")] == [("motion", 1)]

    def test_maximum_number(self):
        with mock.patch("classes.notifications.notificationManager.MAX_NOTIFICATIONS", 3):
            for index in range(5):
                assert self.instance.notify(str(index)) == True

        assert self.get_titles(self.instance.get_notifications()) == ["4", "3", "2"]

    def test_expired(self):
        assert self.instance.notify("short", timeToLive=1) == self.instance.notify("long") == True
        assert self.instance.notificationsCount == 2
        time.sleep(1.2)
        assert self.get_titles(self.instance.get_notifications()) == ["long"]

        # the next one removes it from the storage
        assert self.instance.notify("new") == True
        assert len(self.instance._elementStorage.read_elements()) == 2

    def test_damaged_record(self):
        assert self.instance._elementStorage.save_element({"uuid": "damaged"}) == self.instance.notify("a") == True
        assert self.get_titles(self.instance.get_notifications()) == ["a"]
        assert self.instance._elementStorage.save_element({"uuid": "damaged"}) == True
        assert self.instance.note_reader({"elements": [{"uuid": "damaged"}]}, ["damaged"], "tetrew") == False

    def test_read(self):
        for title in ["a", "b", "c"]:
            assert self.instance.notify(title) == True

        self.receivedEvents.clear()
        uuid = self.instance.get_notifications()[0].uuid
        assert self.instance.read_notification(uuid, "tetrew") == self.instance.read_notification(uuid, "tetrew") == True
        assert (type(self.receivedEvents[0]).__name__, self.receivedEvents[0].notificationReader, len(self.receivedEvents)) == ("NotificationRead", "tetrew", 1)
        assert self.get_titles(self.instance.get_unread_notifications("tetrew")) == ["b", "a"]
        assert self.instance.read_notifications("tetrew") == 2
        assert self.instance.read_notifications("tetrew") == 0

        # the other users did not read them
        assert len(self.instance.get_unread_notifications("lea")) == 3

    def test_read_refused(self):
        assert self.instance.notify("a") == True
        uuid = self.instance.get_notifications()[0].uuid
        self.receivedEvents.clear()
        assert self.instance.read_notification("unknown", "tetrew") == self.instance.read_notification(uuid, "") == self.instance.read_notification(uuid, None) == False
        assert self.instance.read_notifications("two\nlines") == 0
        assert self.get_events_names() == ["NotificationNotFound", "FailedReadNotification", "FailedReadNotification", "FailedReadNotification"]

        # removed by another program at the same time
        with mock.patch.object(self.instance, "get_notification", return_value=Notification(notificationTitle="removed")):
            assert self.instance.read_notification("removed", "tetrew") == self.instance.remove_notification("removed") == False
        assert self.get_events_names() == ["FailedReadNotification", "FailedUnregisterNotification"]

        self.instance.lock()
        assert (self.instance.read_notification(uuid, "tetrew"), self.instance.read_notifications("tetrew")) == (False, 0)

    def test_remove(self):
        for title in ["a", "b", "c"]:
            assert self.instance.notify(title) == True

        self.receivedEvents.clear()
        uuid = self.instance.get_notifications()[0].uuid
        assert (self.instance.remove_notification(uuid), self.instance.remove_notification(uuid)) == (True, False)
        assert self.get_events_names() == ["NotificationUnregistered", "NotificationNotFound"]
        assert self.instance.remove_notifications() == 2
        assert (self.instance.remove_notifications(), self.instance.notificationsCount) == (0, 0)

        self.instance.lock()
        assert (self.instance.remove_notification(uuid), self.instance.remove_notifications()) == (False, 0)

    def test_storage_not_written(self):
        assert self.instance.notify("a") == True
        self.receivedEvents.clear()
        notification = Notification(notificationTitle="a", readOnly=False)

        with mock.patch.object(self.instance._elementStorage, "write_data", return_value=False):
            assert self.instance.send_notification(notification) == False
            assert (self.instance.read_notifications("tetrew"), self.instance.remove_notifications()) == (0, 0)

        # the refused one takes back its own count
        assert notification.notificationCount == 1
        assert self.get_events_names() == ["FailedSendNotification", "FailedReadNotification", "FailedUnregisterNotification"]

        # the class of a mod which can not be saved
        with mock.patch.object(NotificationTool, "get_notification_record", return_value={}):
            assert self.instance.send_notification(notification) == False
            assert self.instance.read_notifications("tetrew") == 0

    def test_storage_not_read(self):
        assert self.instance.notify("a") == True

        with mock.patch.object(self.instance._elementStorage, "read_elements", return_value=None):
            assert self.instance.get_notifications() == []
        assert self.instance.notificationsCount == 1

        # nothing changed: the storage is not read again
        with mock.patch.object(self.instance._elementStorage, "read_elements", side_effect=AssertionError):
            assert self.instance.notificationsCount == 1

    def test_storage_without_version(self):
        manager = NotificationManager(readOnly=False)
        assert manager.open(ElementStorage(readOnly=False)) == True
        assert manager.notify("a") == manager.notify("b") == True
        assert self.get_titles(manager.get_notifications()) == ["b", "a"]

    def test_event_text(self):
        assert (self.instance.notify("motion", "secret place"), self.instance.notify("", "secret place")) == (True, False)
        content = open(self.instance.logFilePath, encoding="utf-8").read()
        assert "notification sent: motion" in content
        assert "failed send notification: no title" in content
