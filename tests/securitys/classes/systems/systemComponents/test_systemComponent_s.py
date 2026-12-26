"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.systemComponent import *

class Test_systemComponent_s(unittest.TestCase):
    """
        security testing class of the SystemComponent

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
    """

    def setUp(self):
        self.systemComponent = SystemComponent(
            componentName="test component",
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
        self.systemComponent.lock()
        checksum = self.systemComponent.checksum

        for attributeName, forgedValue in [
            ("componentName", "new component"),
            ("systemId", 8),
            ("componentType", "forged"),
            ("description", "forged"),
            ("readOnly", False)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.systemComponent, attributeName, forgedValue)

        assert self.systemComponent.update({"systemId": 666, "readOnly": False}) == False
        assert self.systemComponent.from_dict(SystemComponent(readOnly=False).to_dict()) == False
        self.systemComponent.extraData["forged"] = True
        self.systemComponent.tags.append("forged")
        assert self.systemComponent.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.systemComponent.to_dict()

        for key in data.keys():
            if key != "checksum" and not key.startswith("str"):
                target = SystemComponent(readOnly=False)
                checksum = target.checksum
                truncated = data.copy()
                del truncated[key]

                if target.from_dict(truncated) == False:
                    assert target.checksum == checksum, key

        for key in ["componentName", "systemId", "componentType"]:
            truncated = data.copy()
            del truncated[key]
            assert SystemComponent(readOnly=False).from_dict(truncated) == False, key

    def test_security_corrupted_payloads(self):
        checksum = self.systemComponent.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.systemComponent.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.systemComponent.from_bytes(payload) == False

        assert self.systemComponent.checksum == checksum

    def test_security_component_of_another_type_is_refused(self):
        data = self.systemComponent.to_dict() | {"componentType": "forgedComponent"}
        assert self.systemComponent.from_dict(data) == False
        assert self.systemComponent.componentType == "systemComponent"
