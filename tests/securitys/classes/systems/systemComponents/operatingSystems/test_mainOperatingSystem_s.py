"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.operatingSystems.mainOperatingSystem import *

class Test_mainOperatingSystem_s(unittest.TestCase):
    """
        security testing class of the MainOperatingSystem

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
    """

    def setUp(self):
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(OperatingSystemTool, "get_operating_system_informations", return_value={"name": "Windows", "release": "11", "version": "10.0.26100"})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainOperatingSystem = MainOperatingSystem(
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
        self.mainOperatingSystem.lock()
        checksum = self.mainOperatingSystem.checksum

        for attributeName, forgedValue in [
            ("systemId", 8),
            ("componentName", "Windows"),
            ("operatingSystemRelease", "11"),
            ("operatingSystemVersion", "10.0.26100"),
            ("componentType", "forged"),
            ("description", "forged"),
            ("readOnly", False)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.mainOperatingSystem, attributeName, forgedValue)

        assert self.mainOperatingSystem.update({"systemId": 666, "readOnly": False}) == False
        assert self.mainOperatingSystem.from_dict(MainOperatingSystem(readOnly=False).to_dict()) == False
        self.mainOperatingSystem.extraData["forged"] = True
        self.mainOperatingSystem.tags.append("forged")
        assert self.mainOperatingSystem.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.mainOperatingSystem.to_dict()

        for key in data.keys():
            if key != "checksum" and not key.startswith("str"):
                target = MainOperatingSystem(readOnly=False)
                checksum = target.checksum
                truncated = data.copy()
                del truncated[key]

                if target.from_dict(truncated) == False:
                    assert target.checksum == checksum, key

        for key in ["systemId", "componentName", "operatingSystemRelease", "operatingSystemVersion", "componentType"]:
            truncated = data.copy()
            del truncated[key]
            assert MainOperatingSystem(readOnly=False).from_dict(truncated) == False, key

    def test_security_corrupted_payloads(self):
        checksum = self.mainOperatingSystem.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.mainOperatingSystem.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.mainOperatingSystem.from_bytes(payload) == False

        assert self.mainOperatingSystem.checksum == checksum

    def test_security_component_of_another_type_is_refused(self):
        data = self.mainOperatingSystem.to_dict() | {"componentType": "forgedComponent"}
        assert self.mainOperatingSystem.from_dict(data) == False
        assert self.mainOperatingSystem.componentType == "mainOperatingSystem"
