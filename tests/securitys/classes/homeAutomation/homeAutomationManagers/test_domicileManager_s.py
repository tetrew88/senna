"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.domicileManager import *
from tests.commons.testHelpers.testStorages import *

class Test_domicileManager_s(DomicilesTests, unittest.TestCase):
    """
        security testing class of the DomicileManager

            heritage:
                DomicilesTests

            test list:
                free values never in the events and in the log
                copies given by the manager
                damaged file never replaced
    """

    def test_security_free_values(self):
        manager = self.create_manager()
        domicile = manager.get_domicile(self.domicileId)
        domicile.description = "valeur-secrete"
        domicile.domicilePlaces[0].extraData = {"token": "jeton-secret"}
        assert manager.update_domicile(domicile) == manager.remove_domicile(self.domicileId) == True

        for text in [LogFileTool.read_file(manager.logFilePath), *[event.to_json() for event in self.receivedEvents]]:
            for secret in ["valeur-secrete", "jeton-secret", os.path.basename(self.directory)]:
                assert secret not in text

    def test_security_copies(self):
        manager = self.create_manager()
        domicile = manager.get_domicile(self.domicileId)
        domicile.domicileStatus = "night"
        domicile.remove_place(self.room.placeId)
        self.room.placeName = "Autre"
        assert manager.get_domicile(self.domicileId).domicileStatus == "occupied"
        assert manager.get_place(self.room.placeId).placeName == "Salon"

    def test_security_damaged_file(self):
        manager = self.create_manager()
        storagePath = manager._elementStorage.storagePath

        with open(storagePath, "wb") as savedFile:
            savedFile.write(b"damaged")
        assert manager.create_domicile("Maison") is None
        assert manager.remove_domicile(self.domicileId) == manager.is_available() == False

        with open(storagePath, "rb") as savedFile:
            assert savedFile.read() == b"damaged"