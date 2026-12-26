"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.systemStockages.mainRam import *

class Test_mainRam_s(unittest.TestCase):
    """
        security testing class of the MainRam

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
                folder_can_not_be_injected
    """

    def setUp(self):
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(RamTool, "get_ram_informations", return_value={"totalMemory": 1000, "usedMemory": 250, "availableMemory": 750, "usagePercentage": 25.0})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainRam = MainRam(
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
        self.mainRam.lock()
        checksum = self.mainRam.checksum

        for attributeName, forgedValue in [
            ("systemId", 8),
            ("componentName", "ram"),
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
                setattr(self.mainRam, attributeName, forgedValue)

        assert self.mainRam.update({"systemId": 666, "readOnly": False}) == False
        assert self.mainRam.from_dict(MainRam(readOnly=False).to_dict()) == False
        self.mainRam.extraData["forged"] = True
        self.mainRam.tags.append("forged")
        assert self.mainRam.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.mainRam.to_dict()

        for key in data.keys():
            if key != "checksum" and not key.startswith("str"):
                target = MainRam(readOnly=False)
                checksum = target.checksum
                truncated = data.copy()
                del truncated[key]

                if target.from_dict(truncated) == False:
                    assert target.checksum == checksum, key

        for key in ["systemId", "componentName", "stockageTotalMemory", "stockageUsedMemory", "stockageAvailableMemory", "stockageUsagePercentage", "componentType"]:
            truncated = data.copy()
            del truncated[key]
            assert MainRam(readOnly=False).from_dict(truncated) == False, key

    def test_security_corrupted_payloads(self):
        checksum = self.mainRam.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.mainRam.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.mainRam.from_bytes(payload) == False

        assert self.mainRam.checksum == checksum

    def test_security_component_of_another_type_is_refused(self):
        data = self.mainRam.to_dict() | {"componentType": "forgedComponent"}
        assert self.mainRam.from_dict(data) == False
        assert self.mainRam.componentType == "mainRam"

    def test_security_folder_can_not_be_injected(self):
        checksum = self.mainRam.checksum

        assert self.mainRam.from_dict(self.mainRam.to_dict() | {"folderPath": "folder"}) == False
        assert self.mainRam.update({"folderPath": "folder"}) == False
        assert self.mainRam.checksum == checksum
