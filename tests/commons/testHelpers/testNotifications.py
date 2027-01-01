"""
    tools shared by the tests of the notifications: managers which use the same storage, as several programs of the same computer
"""

"""extra import"""
import os

"""core imports"""
from classes.notifications.notificationManager import NotificationManager
from tests.commons.testHelpers.testStorages import *

class NotificationsTests(StoragesTests):
    """
        mother of the tests which use a manager of notifications: nothing is written in the folder of the user
    """
    def setUp(self):
        StoragesTests.setUp(self)
        self.manager = self.create_notification_manager()

    def create_notification_manager(self):
        """
            method used for create a manager which keeps its events in receivedEvents: called twice, two programs use the same notifications
        """
        manager = NotificationManager.create_computer_manager(os.path.join(self.directory, "notifications"))
        assert manager.is_available() == True
        manager.on_event = self.receivedEvents.append

        return manager

    def get_titles(self, notifications: list):
        """
            method used for get the titles of notifications
        """
        return [notification.notificationTitle for notification in notifications]
