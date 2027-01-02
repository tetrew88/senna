"""extra import"""
import unittest

"""core imports"""
from classes.backups.backup import *

class Test_backup_s(unittest.TestCase):
    """
        security testing class of the Backup

            test list:
                a category can not write a false line in the log
                a very deep content is refused without stopping the program
    """

    def test_security_false_line(self):
        for name in ("home\n2027-01-02 INFO false", "home\r", "home\x1b[0m", "home\u2028line"):
            for attribute in ("backupName", "backupCategory", "backupOwner"):
                with self.assertRaises(TypeError):
                    Backup(**{attribute: name})

    def test_security_deep_content(self):
        content = {}

        for index in range(100000):
            content = {"a": content}

        assert Backup.check_content_conformity(content) == False

        # emptied from the top: python does not have to erase the levels one in the other
        while content != {}:
            content = content.pop("a")
