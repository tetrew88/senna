"""extra import"""
import unittest

"""core imports"""
from classes.backups.backup import *

class Test_backup_f(unittest.TestCase):
    """
        functional testing class of the Backup

            test list:
                a backup copied in json keeps its content
    """

    def test_functional_json(self):
        content = {"items": ["é", 1, 2.5, None, True], "places": {"4x3": {"clock": [0, 0, 0]}}}
        backup = Backup(backupName="my home", backupContent=content)
        copiedBackup = Backup.__init_from_json__(backup.to_json())
        assert (copiedBackup.backupContent, copiedBackup.uuid) == (content, backup.uuid)
