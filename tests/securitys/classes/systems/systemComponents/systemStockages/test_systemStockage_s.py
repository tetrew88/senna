"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.systems.systemComponents.systemStockages.systemStockage import *

class Test_systemStockage_s(unittest.TestCase):
    """
        security testing class of the SystemStockage

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
                nothing_is_written_on_the_disk
    """

    def setUp(self):
        self.directory = FolderTool.get_folder_path(str(Path(__file__).parent))

        self.systemStockage = SystemStockage(
            folderPath=self.directory,
            componentName="test disk",
            stockageTotalMemory=1000,
            stockageUsedMemory=250,
            stockageAvailableMemory=750,
            stockageUsagePercentage=25.0,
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
        self.systemStockage.lock()
        checksum = self.systemStockage.checksum

        for attributeName, forgedValue in [
            ("folderPath", "forged/path"),
            ("componentName", "new disk"),
            ("stockageTotalMemory", 2000),
            ("stockageUsedMemory", 500),
            ("stockageAvailableMemory", 1500),
            ("stockageUsagePercentage", 25.5),
            ("systemId", 8),
            ("strStockageTotalMemory", "1000 B"),
            ("strStockageUsedMemory", "250 B"),
            ("strStockageAvailableMemory", "750 B"),
            ("componentType", "forged"),
            ("description", "forged"),
            ("readOnly", False)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.systemStockage, attributeName, forgedValue)

        assert self.systemStockage.update({"systemId": 666, "readOnly": False}) == False
        assert self.systemStockage.from_dict(SystemStockage(readOnly=False).to_dict()) == False
        self.systemStockage.extraData["forged"] = True
        self.systemStockage.tags.append("forged")
        assert self.systemStockage.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.systemStockage.to_dict()

        for key in data.keys():
            if key != "checksum" and not key.startswith("str"):
                target = SystemStockage(readOnly=False)
                checksum = target.checksum
                truncated = data.copy()
                del truncated[key]

                if target.from_dict(truncated) == False:
                    assert target.checksum == checksum, key

        for key in ["folderPath", "componentName", "stockageTotalMemory", "stockageUsedMemory", "stockageAvailableMemory", "stockageUsagePercentage", "systemId", "componentType"]:
            truncated = data.copy()
            del truncated[key]
            assert SystemStockage(readOnly=False).from_dict(truncated) == False, key

    def test_security_corrupted_payloads(self):
        checksum = self.systemStockage.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.systemStockage.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.systemStockage.from_bytes(payload) == False

        assert self.systemStockage.checksum == checksum

    def test_security_component_of_another_type_is_refused(self):
        data = self.systemStockage.to_dict() | {"componentType": "forgedComponent"}
        assert self.systemStockage.from_dict(data) == False
        assert self.systemStockage.componentType == "systemStockage"

    def test_security_nothing_is_written_on_the_disk(self):
        with tempfile.TemporaryDirectory() as directory:
            missingPath = str(Path(directory) / "missing")
            stockage = SystemStockage(folderPath=missingPath, readOnly=False)
            stockage.refresh()
            stockage.folderPath = missingPath
            assert list(Path(directory).iterdir()) == []
