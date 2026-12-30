"""
    tools shared by the tests of the storages and of the managers of the home: temporary folder, received events
"""

"""extra import"""
import os
import shutil
import tempfile

"""core imports"""
from classes.homeAutomation.domiciles.places.exteriors.exterior import Exterior
from classes.homeAutomation.domiciles.places.rooms.room import Room
from classes.homeAutomation.homeAutomationManagers.domicileManager import DomicileManager
from classes.storages.encryptedElementStorage import EncryptedElementStorage

class StoragesTests:
    """
        mother of the tests which use a storage: nothing is written in the folder of the user
    """
    def setUp(self):
        self.directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.directory, ignore_errors=True)
        self.receivedEvents = []

    def create_storage(self, isOpened: bool = True):
        """
            method used for create a storage in the temporary folder: called twice, two programs use the same file
        """
        storage = EncryptedElementStorage(storageName="tests", storagePath=os.path.join(self.directory, "elements", "elements.sen"), readOnly=False)

        if isOpened:
            assert storage.open() == True

        return storage

    def get_events_names(self):
        """
            method used for get the names of the classes of the received events, then forget them
        """
        names = [type(event).__name__ for event in self.receivedEvents]
        self.receivedEvents.clear()

        return names


class DomicilesTests(StoragesTests):
    """
        mother of the tests which use a domicile: Maison, occupied, with a room (Salon) and an exterior (Jardin)
    """
    def create_manager(self, managerClass: type = DomicileManager):
        """
            method used for create a manager which keeps its events in receivedEvents
        """
        manager = managerClass(managerName="domiciles", logFilePath=os.path.join(self.directory, "logs", "domiciles.log"), readOnly=False)
        manager.on_event = self.receivedEvents.append
        assert manager.open(self.create_storage()) == True
        self.domicileId = manager.create_domicile("Maison", "occupied", 1).domicileId
        self.room = Room(placeName="Salon", placeType="livingRoom", readOnly=False)
        self.exterior = Exterior(placeName="Jardin", placeType="garden", readOnly=False)
        assert manager.add_place(self.domicileId, self.room) == manager.add_place(self.domicileId, self.exterior) == True
        self.receivedEvents.clear()

        return manager
