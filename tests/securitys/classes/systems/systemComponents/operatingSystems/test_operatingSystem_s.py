"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.operatingSystems.operatingSystem import *

class Test_operatingSystem_s(unittest.TestCase):
    """
        security testing class of the OperatingSystem

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
    """

    def setUp(self):
        self.operatingSystem = OperatingSystem(
            componentName="Windows",
            operatingSystemRelease="11",
            operatingSystemVersion="10.0.26100",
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
        self.operatingSystem.lock()
        checksum = self.operatingSystem.checksum

        for attributeName, forgedValue in [
            ("componentName", "Linux"),
            ("operatingSystemRelease", "12"),
            ("operatingSystemVersion", "12.0.1"),
            ("systemId", 8),
            ("componentType", "forged"),
            ("description", "forged"),
            ("readOnly", False)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystem, attributeName, forgedValue)

        assert self.operatingSystem.update({"systemId": 666, "readOnly": False}) == False
        assert self.operatingSystem.from_dict(OperatingSystem(readOnly=False).to_dict()) == False
        self.operatingSystem.extraData["forged"] = True
        self.operatingSystem.tags.append("forged")
        assert self.operatingSystem.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.operatingSystem.to_dict()

        for key in data.keys():
            if key != "checksum" and not key.startswith("str"):
                target = OperatingSystem(readOnly=False)
                checksum = target.checksum
                truncated = data.copy()
                del truncated[key]

                if target.from_dict(truncated) == False:
                    assert target.checksum == checksum, key

        for key in ["componentName", "operatingSystemRelease", "operatingSystemVersion", "systemId", "componentType"]:
            truncated = data.copy()
            del truncated[key]
            assert OperatingSystem(readOnly=False).from_dict(truncated) == False, key

    def test_security_corrupted_payloads(self):
        checksum = self.operatingSystem.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.operatingSystem.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.operatingSystem.from_bytes(payload) == False

        assert self.operatingSystem.checksum == checksum

    def test_security_component_of_another_type_is_refused(self):
        data = self.operatingSystem.to_dict() | {"componentType": "forgedComponent"}
        assert self.operatingSystem.from_dict(data) == False
        assert self.operatingSystem.componentType == "operatingSystem"
