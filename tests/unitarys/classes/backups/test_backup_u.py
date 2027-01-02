"""extra import"""
import unittest

"""core imports"""
from classes.backups.backup import *
from tests.commons.commonClassTests_u import *

class Test_backup_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Backup

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                content
                update and from_dict
    """

    coreClass = Backup
    def setUp(self):
        self.instance = Backup(backupName="my home", backupCategory="home", backupOwner="tetrew", backupDate="2027-01-02T05:00:00+00:00", backupContent={"items": ["clock"]}, id=1, readOnly=False)

    def test_creation(self):
        backup = Backup()
        assert (backup.backupName, backup.backupCategory, backup.backupOwner, backup.backupDate, backup.backupIsAutomatic, backup.backupContent) == ("", "home", "", "", False, {})
        assert (backup.isConform, self.instance.isConform, "backupName: my home" in str(self.instance)) == (True, True, True)
        assert backup.backupContent is not Backup().backupContent
        assert Backup.get_hidden_attributes_names() == ["backupName", "backupOwner", "backupContent"]

    def test_attributes(self):
        values = {
            "backupName": (["new", "", "x" * 50], [1, None, "x" * 51, "two\nlines", " space"]),
            "backupCategory": (["home", "my mod"], ["", 1, None, "x" * 51, "two\nlines"]),
            "backupOwner": (["lea", ""], [1, None, "x" * 51, "two\nlines"]),
            "backupDate": (["2027-01-02T05:00:00+00:00", ""], ["tomorrow", None, 1]),
            "backupIsAutomatic": ([True, False], [1, None, "True"]),
            "backupContent": ([{}, {"a": [1, None, {"b": "é"}]}], [1, "a", [], {1: "key"}, {"a": (1, 2)}, {"a": float("nan")}, {"a": print}, {"a": "x" * MAX_BACKUP_CONTENT_LENGTH}])
        }

        for name, (goodValues, badValues) in values.items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(Backup(**{name: value}), name) == value

            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)
                with self.assertRaises(TypeError):
                    Backup(**{name: value})

            with self.assertRaises(PermissionError):
                setattr(Backup(), name, goodValues[0])

            backup = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", 1)
            assert (self.instance.isConform, self.instance.to_dict()) == (False, {})
            setattr(self.instance, f"_{name}", backup)

        assert self.instance.isConform == True

    def test_content(self):
        content = self.instance.get_content_copy()
        content["items"].append("memo")
        assert (content, self.instance.backupContent) == ({"items": ["clock", "memo"]}, {"items": ["clock"]})
        # a content which contains itself
        content["content"] = content
        assert Backup.check_content_conformity(content) == False

    def test_update_and_from_dict(self):
        assert self.instance.update({"backupName": "other", "backupContent": {"items": []}}) == True
        data = self.instance.to_dict()
        backup = Backup(readOnly=False)
        assert (backup.from_dict(data), backup.backupName, backup.backupContent, backup.backupOwner) == (True, "other", {"items": []}, "tetrew")
        # a bad data: the class takes back its values
        assert (backup.from_dict({**data, "backupContent": 1}), backup.from_dict(1), backup.backupName) == (False, False, "other")
        assert (Backup().update({"backupName": "x"}), self.instance.update(1)) == (False, False)
