"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.mainSystemComponent import *

class Test_mainSystemComponent_s(unittest.TestCase):
    """
        security testing class of the MainSystemComponent

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
    """

    def setUp(self):
        self.mainSystemComponent = MainSystemComponent(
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
        self.mainSystemComponent.lock()
        checksum = self.mainSystemComponent.checksum

        for attributeName, forgedValue in [
            ("systemId", 8),
            ("componentName", ""),
            ("componentType", "forged"),
            ("description", "forged"),
            ("readOnly", False)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.mainSystemComponent, attributeName, forgedValue)

        assert self.mainSystemComponent.update({"systemId": 666, "readOnly": False}) == False
        assert self.mainSystemComponent.from_dict(MainSystemComponent(readOnly=False).to_dict()) == False
        self.mainSystemComponent.extraData["forged"] = True
        self.mainSystemComponent.tags.append("forged")
        assert self.mainSystemComponent.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.mainSystemComponent.to_dict()

        for key in data.keys():
            if key != "checksum" and not key.startswith("str"):
                target = MainSystemComponent(readOnly=False)
                checksum = target.checksum
                truncated = data.copy()
                del truncated[key]

                if target.from_dict(truncated) == False:
                    assert target.checksum == checksum, key

        for key in ["systemId", "componentName", "componentType"]:
            truncated = data.copy()
            del truncated[key]
            assert MainSystemComponent(readOnly=False).from_dict(truncated) == False, key

    def test_security_corrupted_payloads(self):
        checksum = self.mainSystemComponent.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.mainSystemComponent.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.mainSystemComponent.from_bytes(payload) == False

        assert self.mainSystemComponent.checksum == checksum

    def test_security_component_of_another_type_is_refused(self):
        data = self.mainSystemComponent.to_dict() | {"componentType": "forgedComponent"}
        assert self.mainSystemComponent.from_dict(data) == False
        assert self.mainSystemComponent.componentType == "mainSystemComponent"
