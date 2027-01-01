"""extra import"""
import unittest

"""core imports"""
from classes.notifications.notificationManager import *
from tests.commons.testHelpers.testNotifications import *

class Test_notificationManager_s(NotificationsTests, unittest.TestCase):
    """
        security testing class of the NotificationManager

            heritage:
                NotificationsTests

            test list:
                the text is never in the log, in an event or in the file
                an error in the on_event of a mod does not prevent the sending
                a program which sends without end does not fill the computer
    """

    def test_security_text(self):
        assert self.manager.notify("door", "the code is 4812") == self.manager.notify("door", "the code is 4812") == True
        assert self.manager.read_notifications("tetrew") == self.manager.remove_notifications() == 1
        assert self.manager.notify("door", "the code is 4812") == True

        for event in self.receivedEvents:
            assert "4812" not in str(event)

        directory = os.path.join(self.directory, "notifications")
        for name in os.listdir(directory):
            with open(os.path.join(directory, name), "rb") as file:
                assert b"4812" not in file.read(), name

    def test_security_crashed_mod(self):
        def on_event(event):
            raise RuntimeError("error of the mod")

        self.manager.on_event = on_event
        assert self.manager.notify("a") == True
        assert self.manager.notificationsCount == 1

    def test_security_flood(self):
        for index in range(MAX_NOTIFICATIONS + 20):
            self.manager.notify(f"message {index}")

        assert self.manager.notificationsCount == len(self.manager._elementStorage.read_elements()) == MAX_NOTIFICATIONS
