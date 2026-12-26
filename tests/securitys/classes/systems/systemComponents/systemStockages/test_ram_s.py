"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.systemStockages.ram import *

class Test_ram_s(unittest.TestCase):
    """
        security testing class of the Ram

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
                folder_can_not_be_injected
    """

    def setUp(self):
        self.ram = Ram(
            componentName="ram",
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
        self.ram.lock()
        checksum = self.ram.checksum

        for attributeName, forgedValue in [
            ("componentName", "new ram"),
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
                setattr(self.ram, attributeName, forgedValue)

        assert self.ram.update({"systemId": 666, "readOnly": False}) == False
        assert self.ram.from_dict(Ram(readOnly=False).to_dict()) == False
        self.ram.extraData["forged"] = True
        self.ram.tags.append("forged")
        assert self.ram.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.ram.to_dict()

        for key in data.keys():
            if key != "checksum" and not key.startswith("str"):
                target = Ram(readOnly=False)
                checksum = target.checksum
                truncated = data.copy()
                del truncated[key]

                if target.from_dict(truncated) == False:
                    assert target.checksum == checksum, key

        for key in ["componentName", "stockageTotalMemory", "stockageUsedMemory", "stockageAvailableMemory", "stockageUsagePercentage", "systemId", "componentType"]:
            truncated = data.copy()
            del truncated[key]
            assert Ram(readOnly=False).from_dict(truncated) == False, key

    def test_security_corrupted_payloads(self):
        checksum = self.ram.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.ram.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.ram.from_bytes(payload) == False

        assert self.ram.checksum == checksum

    def test_security_component_of_another_type_is_refused(self):
        data = self.ram.to_dict() | {"componentType": "forgedComponent"}
        assert self.ram.from_dict(data) == False
        assert self.ram.componentType == "ram"

    def test_security_folder_can_not_be_injected(self):
        checksum = self.ram.checksum
        data = self.ram.to_dict()

        for forgedData in [{"folderPath": "folder"}, {"folderExists": True}, {"includeContent": True}]:
            assert self.ram.from_dict(data | forgedData) == False
            assert self.ram.checksum == checksum

        with self.assertRaises(ValueError):
            Ram.__init_from_dict__(data | {"folderPath": "folder"})
