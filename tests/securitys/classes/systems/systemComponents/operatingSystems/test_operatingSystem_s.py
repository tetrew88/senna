"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.operatingSystems.operatingSystem import *
from tests.commons.commonSystemComponentTests_s import *

class Test_operatingSystem_s(CommonSystemComponentTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystem

            heritage:
                CommonSystemComponentTests_s

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
    """

    coreClass = OperatingSystem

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
        self.instance = self.operatingSystem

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

    def test_security_component_of_another_type_is_refused(self):
        data = self.operatingSystem.to_dict() | {"componentType": "forgedComponent"}
        assert self.operatingSystem.from_dict(data) == False
        assert self.operatingSystem.componentType == "operatingSystem"
