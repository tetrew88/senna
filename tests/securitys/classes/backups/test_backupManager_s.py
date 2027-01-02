"""extra import"""
import unittest
import os

"""core imports"""
from classes.backups.backupManager import *
from tests.commons.testHelpers.testSharedElements import *

class Test_backupManager_s(SharedElementsTests, unittest.TestCase):
    """
        security testing class of the BackupManager

            heritage:
                SharedElementsTests

            test list:
                the name, the owner and the content are never in the log, in the events or readable in the storage
                a false file is refused
                a locked manager changes nothing
    """

    managerClass = BackupManager
    def test_security_private_content(self):
        filePath = os.path.join(self.directory, "home.json")
        assert self.manager.save_backup({"a": "secret-content"}, "home", "secret-owner", "secret-name") == True
        backupUuid = self.manager.get_backups()[0].uuid
        assert self.manager.export_backup(backupUuid, filePath) == self.manager.rename_backup(backupUuid, "secret-other") == True
        assert self.manager.restore_backup(backupUuid, lambda content: False) == False
        assert self.manager.import_backup(filePath, "secret-owner") is not None
        assert self.manager.remove_backup(backupUuid) == True

        for event in self.receivedEvents:
            assert "secret" not in str(event.to_dict())

        for name in (BACKUPS_FILE_NAME, BACKUPS_LOG_FILE_NAME):
            with open(os.path.join(self.directory, "elements", name), "rb") as file:
                assert b"secret" not in file.read()

        # the exported file is readable, but it does not say who made it
        with open(filePath, "rb") as file:
            assert b"secret-owner" not in file.read()

    def test_security_false_file(self):
        filePath = os.path.join(self.directory, "home.json")
        goodData = {"backupFileVersion": 1, "backupName": "x", "backupCategory": "home", "backupDate": "", "backupContent": {"a": 1}}
        badValues = [1, [], {}, {**goodData, "backupFileVersion": 2}, {**goodData, "backupContent": [1]}, {**goodData, "backupCategory": "home\nfalse line"}, {**goodData, "backupName": 1}, {**goodData, "backupDate": "tomorrow"}, {**goodData, "backupContent": {"a": "x" * MAX_BACKUP_CONTENT_LENGTH * 4}}]

        for data in badValues:
            assert JsonFileTool.write_json_file(filePath, data) == True
            assert self.manager.import_backup(filePath) is None

        for text in (b"", b"{", b"\xff\xfe\x00", b"[" * 100000):
            with open(filePath, "wb") as file:
                file.write(text)

            assert self.manager.import_backup(filePath) is None

        assert (self.manager.import_backup(self.directory), self.manager.import_backup("\0"), self.manager.get_backups()) == (None, None, [])

    def test_security_locked_manager(self):
        filePath = os.path.join(self.directory, "home.json")
        assert self.manager.save_backup({"a": 1}) == True
        backupUuid = self.manager.get_backups()[0].uuid
        self.manager.lock()
        assert (self.manager.save_backup({"a": 2}), self.manager.save_backup({"a": 2}, isAutomatic=True), self.manager.remove_backup(backupUuid)) == (False, False, False)
        assert (self.manager.restore_backup(backupUuid, lambda content: True), self.manager.export_backup(backupUuid, filePath), self.manager.import_backup(filePath)) == (False, False, None)
        assert (os.path.exists(filePath), len(self.manager.get_backups())) == (False, 1)
