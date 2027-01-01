"""extra import"""
import subprocess
import sys
import threading
import unittest

"""core imports"""
from classes.notifications.notificationManager import *
from tests.commons.testHelpers.testNotifications import *

class Test_notificationManager_f(NotificationsTests, unittest.TestCase):
    """
        functional testing class of the NotificationManager

            heritage:
                NotificationsTests

            test scenarios:
                1. a program sends a notification, the home page of another program shows it, then its user reads it
                2. several programs send notifications at the same time: nothing is lost
                3. the notifications are found again after a restart
                4. the notification of a mod is shown by a program which does not have this mod
                5. the notifications do not load the home automation
    """

    def test_functional_two_programs(self):
        home = self.create_notification_manager()
        assert home.get_unread_notifications("tetrew") == []
        assert self.manager.notify("motion", "corridor", "warning", "house") == True
        notification = home.get_unread_notifications("tetrew")[0]
        assert (notification.notificationTitle, notification.notificationSender) == ("motion", "house")
        assert home.read_notification(notification.uuid, "tetrew") == True
        assert self.manager.get_unread_notifications("tetrew") == []
        assert len(self.manager.get_unread_notifications("lea")) == 1

    def test_functional_same_time(self):
        managers = [self.create_notification_manager() for index in range(4)]

        def send(manager, name):
            for index in range(5):
                manager.notify(f"{name} {index}")
                manager.notify("same for all")

        threads = [threading.Thread(target=send, args=(manager, index)) for index, manager in enumerate(managers)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        notifications = self.manager.get_notifications()
        assert len(notifications) == 21
        assert [notification.notificationCount for notification in notifications if notification.notificationTitle == "same for all"] == [20]

    def test_functional_restart(self):
        assert self.manager.notify("a") == self.manager.notify("b") == True
        assert self.manager.read_notification(self.manager.get_notifications()[0].uuid, "tetrew") == True
        assert self.get_titles(self.create_notification_manager().get_unread_notifications("tetrew")) == ["a"]

    def test_functional_mod(self):
        class PictureNotification(Notification):
            """
                notification of a mod
            """
            pass

        assert self.manager.send_notification(PictureNotification(notificationTitle="picture", readOnly=False)) == True
        storage = self.manager._elementStorage
        record = storage.read_elements()[0]
        record["notificationClassesNames"][0] = "ClassOfAnotherProgram"
        record["notificationData"]["picture"] = "cat.png"
        assert storage.save_element(record) == True

        home = self.create_notification_manager()
        assert type(home.get_notifications()[0]) is Notification
        assert home.read_notifications("tetrew") == 1

        # nothing of the mod is lost
        record = storage.read_elements()[0]
        assert (record["notificationClassesNames"][0], record["notificationData"]["picture"], record["notificationData"]["notificationReaders"]) == ("ClassOfAnotherProgram", "cat.png", ["tetrew"])

    def test_functional_without_home_automation(self):
        # another program: this one already uses the home automation
        code = "import sys, classes.notifications.notificationManager; print([name for name in sys.modules if name.startswith('classes.homeAutomation')])"
        answer = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=60)
        assert answer.stdout.strip() == "[]", answer.stderr
