"""extra import"""
import unittest
import os

"""core imports"""
from classes.backups.backupManager import *
from tests.commons.testHelpers.testSharedElements import *

class Test_backupManager_f(SharedElementsTests, unittest.TestCase):
    """
        functional testing class of the BackupManager

            heritage:
                SharedElementsTests

            test list:
                the home page of a computer comes on another one
                two programs see the same backups
    """

    managerClass = BackupManager
    def test_functional_two_computers(self):
        filePath = os.path.join(self.directory, "home.json")
        otherManager = BackupManager.create_computer_manager(os.path.join(self.directory, "otherComputer"))
        home = {"items": ["widget:clock", "page:memo"], "places": {"8x5": {"widget:clock": [0, 0, 0, 4, 2]}}}
        assert self.manager.save_backup(home, owner="tetrew", name="Salon") == True
        assert self.manager.export_backup(self.manager.get_backups()[0].uuid, filePath) == True
        received = []
        backup = otherManager.import_backup(filePath, "habitant")
        assert otherManager.restore_backup(backup.uuid, lambda content: received.append(content) is None) == True
        assert (received, self.manager.get_backup(backup.uuid)) == ([home], None)

    def test_functional_two_programs(self):
        other = self.create_shared_manager()
        assert self.manager.save_backup({"a": 1}) == other.save_backup({"a": 2}) == True
        assert [backup.backupContent["a"] for backup in self.manager.get_backups()] == [2, 1]
        assert (self.manager.remove_backup(other.get_backups()[0].uuid), len(other.get_backups())) == (True, 1)
