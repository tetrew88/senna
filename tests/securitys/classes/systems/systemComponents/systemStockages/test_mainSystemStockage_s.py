"""extra import"""
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.systemStockages.mainSystemStockage import *

class Test_mainSystemStockage_s(unittest.TestCase):
    """
        security testing class of the MainSystemStockage

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
    """

    def setUp(self):
        self.directory = FolderTool.get_folder_path(str(Path(__file__).parent))
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(SystemStockageTool, "get_stockage_informations", return_value={"path": "", "name": "test disk", "format": "NTFS", "totalMemory": 1000, "usedMemory": 250, "availableMemory": 750, "usagePercentage": 25.0})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainSystemStockage = MainSystemStockage(
            folderPath=self.directory,
            systemId=7,
            id=1,
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["testTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def test_security_locked_component_can_not_be_changed(self):
        self.mainSystemStockage.lock()
        checksum = self.mainSystemStockage.checksum

        for attributeName, forgedValue in [
            ("folderPath", "forged/path"),
            ("systemId", 8),
            ("componentName", "test disk"),
            ("stockageTotalMemory", 1000),
            ("stockageUsedMemory", 250),
            ("stockageAvailableMemory", 750),
            ("stockageUsagePercentage", 25.0),
            ("strStockageTotalMemory", "1000 B"),
            ("strStockageUsedMemory", "250 B"),
            ("strStockageAvailableMemory", "750 B"),
            ("componentType", "forged"),
            ("description", "forged"),
            ("readOnly", False)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.mainSystemStockage, attributeName, forgedValue)

        assert self.mainSystemStockage.update({"systemId": 666, "readOnly": False}) == False
        assert self.mainSystemStockage.from_dict(MainSystemStockage(readOnly=False).to_dict()) == False
        self.mainSystemStockage.extraData["forged"] = True
        self.mainSystemStockage.tags.append("forged")
        assert self.mainSystemStockage.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.mainSystemStockage.to_dict()

        for key in data.keys():
            if key != "checksum" and not key.startswith("str"):
                target = MainSystemStockage(readOnly=False)
                checksum = target.checksum
                truncated = data.copy()
                del truncated[key]

                if target.from_dict(truncated) == False:
                    assert target.checksum == checksum, key

        for key in ["folderPath", "systemId", "componentName", "stockageTotalMemory", "stockageUsedMemory", "stockageAvailableMemory", "stockageUsagePercentage", "componentType"]:
            truncated = data.copy()
            del truncated[key]
            assert MainSystemStockage(readOnly=False).from_dict(truncated) == False, key

    def test_security_corrupted_payloads(self):
        checksum = self.mainSystemStockage.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.mainSystemStockage.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.mainSystemStockage.from_bytes(payload) == False

        assert self.mainSystemStockage.checksum == checksum

    def test_security_component_of_another_type_is_refused(self):
        data = self.mainSystemStockage.to_dict() | {"componentType": "forgedComponent"}
        assert self.mainSystemStockage.from_dict(data) == False
        assert self.mainSystemStockage.componentType == "mainSystemStockage"
