"""extra import"""
import unittest
import os

"""core imports"""
from classes.backups.backupManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testSharedElements import *

class Test_backupManager_u(SharedElementsTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the BackupManager

            heritage:
                SharedElementsTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                save
                automatic
                rename and remove
                restore
                export and import
    """

    coreClass = BackupManager
    managerClass = BackupManager
    def setUp(self):
        SharedElementsTests.setUp(self)
        self.instance = self.manager

    def test_creation(self):
        assert (self.instance.managerName, self.instance.isConform, self.instance.get_backups()) == ("backups", True, [])
        assert (self.instance.get_element_class(), self.instance.get_max_elements_count()) == (Backup, MAX_BACKUPS)

    def test_save(self):
        assert self.instance.save_backup({"a": 1}, "home", "tetrew", "first") == self.instance.save_backup({"a": 2}, "other") == True
        assert self.get_events_names() == ["BackupRegistered", "BackupRegistered"]
        assert [backup.backupContent for backup in self.instance.get_backups()] == [{"a": 2}, {"a": 1}]
        assert ([backup.backupName for backup in self.instance.get_backups("home", "tetrew")], self.instance.get_backups("home", "")) == (["first"], [])
        assert (len(self.instance.get_backups(owner="")), len(self.instance.get_backups(isAutomatic=False)), self.instance.get_backups(isAutomatic=True)) == (1, 2, [])
        backup = self.instance.get_backups("home")[0]
        assert (TimeTool.check_iso_format_conformity(backup.backupDate), self.instance.get_backup(backup.uuid).backupOwner, self.instance.get_backup("unknown")) == (True, "tetrew", None)

        for values in (({},), (1,), (None,), ({"a": print},), ({"a": 1}, ""), ({"a": 1}, "home", 1), ({"a": 1}, "home", "", "two\nlines"), ({"a": 1}, "home", "", "", 1)):
            assert self.instance.save_backup(*values) == False
            assert self.get_events_names() == ["FailedRegisterBackup"]

    def test_automatic(self):
        assert self.instance.save_backup({"a": "chosen"}, owner="lea") == True

        for number in range(MAX_AUTOMATIC_BACKUPS + 2):
            assert self.instance.save_backup({"a": number}, owner="lea", isAutomatic=True) == True

        assert self.instance.save_backup({"a": 0}, owner="tetrew", isAutomatic=True) == True
        self.receivedEvents.clear()
        # same content: nothing is written
        assert self.instance.save_backup({"a": MAX_AUTOMATIC_BACKUPS + 1}, owner="lea", isAutomatic=True) == True
        assert self.get_events_names() == []
        contents = [backup.backupContent["a"] for backup in self.instance.get_backups(owner="lea", isAutomatic=True)]
        assert contents == list(range(MAX_AUTOMATIC_BACKUPS + 1, 1, -1))
        assert (len(self.instance.get_backups(owner="lea", isAutomatic=False)), len(self.instance.get_backups(owner="tetrew"))) == (1, 1)
        assert self.instance.save_backup({}, isAutomatic=True) == False

    def test_rename_and_remove(self):
        assert self.instance.save_backup({"a": 1}) == True
        backupUuid = self.instance.get_backups()[0].uuid
        self.receivedEvents.clear()
        assert (self.instance.rename_backup(backupUuid, "new"), self.instance.get_backup(backupUuid).backupName) == (True, "new")
        assert (self.instance.rename_backup(backupUuid, 1), self.instance.rename_backup("unknown", "x"), self.instance.get_backup(backupUuid).backupName) == (False, False, "new")
        assert (self.instance.remove_backup(backupUuid), self.instance.remove_backup(backupUuid), self.instance.get_backups()) == (True, False, [])
        assert self.get_events_names() == ["BackupUpdated", "FailedUpdateBackup", "BackupNotFound", "BackupUnregistered", "BackupNotFound"]

    def test_restore(self):
        assert self.instance.save_backup({"a": [1]}) == True
        backupUuid = self.instance.get_backups()[0].uuid
        received = []
        self.receivedEvents.clear()

        def put_content(content):
            received.append(content)
            content["a"].append(2)

            return True

        assert (self.instance.restore_backup(backupUuid, put_content), self.instance.restore_backup(backupUuid, put_content)) == (True, True)
        # the backup did not change
        assert (received, self.instance.get_backup(backupUuid).backupContent) == ([{"a": [1, 2]}] * 2, {"a": [1]})

        for method in (lambda content: False, lambda content: None, lambda content: content["unknown"], None):
            assert self.instance.restore_backup(backupUuid, method) == False

        assert self.instance.restore_backup("unknown", put_content) == False
        assert self.get_events_names() == ["BackupRestored"] * 2 + ["FailedRestoreBackup"] * 4 + ["BackupNotFound"]

    def test_files(self):
        filePath = os.path.join(self.directory, "home.json")
        assert self.instance.save_backup({"a": "é"}, "home", "tetrew", "my home") == True
        backup = self.instance.get_backups()[0]
        self.receivedEvents.clear()
        assert (self.instance.export_backup(backup.uuid, filePath), self.instance.export_backup("unknown", filePath)) == (True, False)
        assert self.instance.export_backup(backup.uuid, os.path.join(self.directory, "unknown", "home.json")) == False
        assert self.get_events_names() == ["BackupExported", "BackupNotFound", "FailedExportBackup"]
        importedBackup = self.instance.import_backup(filePath, "lea", "home")
        assert (importedBackup.backupName, importedBackup.backupOwner, importedBackup.backupContent, importedBackup.backupDate) == ("my home", "lea", {"a": "é"}, backup.backupDate)
        assert (importedBackup.uuid != backup.uuid, len(self.instance.get_backups())) == (True, 2)
        assert (self.instance.import_backup(filePath, "lea", "other"), self.instance.import_backup("unknown"), self.instance.import_backup(None)) == (None, None, None)
        assert self.get_events_names() == ["BackupRegistered", "BackupImported"] + ["FailedImportBackup"] * 3
        # an empty content is read, but not kept
        assert JsonFileTool.write_json_file(filePath, {"backupFileVersion": 1, "backupCategory": "home", "backupContent": {}}) == True
        assert (self.instance.import_backup(filePath), self.get_events_names()) == (None, ["FailedRegisterBackup"])
