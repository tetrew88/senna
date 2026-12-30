"""
    tools shared by the tests of the storages and of the managers of the home: temporary folder, received events
"""

"""extra import"""
import os
import shutil
import tempfile

"""core imports"""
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
