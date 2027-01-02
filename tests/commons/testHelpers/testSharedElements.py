"""
    tools shared by the tests of the notes and of the timers: managers which use the same storage, as several programs of the same computer
"""

"""extra import"""
import os

"""core imports"""
from classes.notes.noteManager import NoteManager
from classes.notifications.notificationManager import NotificationManager
from classes.timers.timerManager import TimerManager
from tests.commons.testHelpers.testStorages import *

class SharedElementsTests(StoragesTests):
    """
        mother of the tests which use a manager of notes or of timers: nothing is written in the folder of the user
    """
    managerClass = NoteManager

    def setUp(self):
        StoragesTests.setUp(self)
        self.manager = self.create_shared_manager()

    def create_shared_manager(self):
        """
            method used for create a manager which keeps its events in receivedEvents: called twice, two programs use the same elements
        """
        manager = self.managerClass.create_computer_manager(os.path.join(self.directory, "elements"))
        assert manager.is_available() == True
        manager.on_event = self.receivedEvents.append

        return manager

    def create_notification_manager(self):
        """
            method used for create the manager which receives the end of the timers
        """
        manager = NotificationManager.create_computer_manager(os.path.join(self.directory, "notifications"))
        assert manager.is_available() == True

        return manager
