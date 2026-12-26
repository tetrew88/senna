"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.processors.processor import *

class Test_processor_s(unittest.TestCase):
    """
        security testing class of the Processor

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
    """

    def setUp(self):
        self.processor = Processor(
            componentName="test processor",
            processorMaxFrequency=4200.0,
            processorMinFrequency=800.0,
            processorCurrentFrequency=3600.0,
            processorUsagePercentage=12.5,
            processorCoreCount=8,
            processorThreadCount=16,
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
        self.processor.lock()
        checksum = self.processor.checksum

        for attributeName, forgedValue in [
            ("componentName", "new processor"),
            ("processorMaxFrequency", 5000.0),
            ("processorMinFrequency", 900.0),
            ("processorCurrentFrequency", 4000.0),
            ("processorUsagePercentage", 50.0),
            ("processorCoreCount", 12),
            ("processorThreadCount", 24),
            ("systemId", 8),
            ("componentType", "forged"),
            ("description", "forged"),
            ("readOnly", False)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.processor, attributeName, forgedValue)

        assert self.processor.update({"systemId": 666, "readOnly": False}) == False
        assert self.processor.from_dict(Processor(readOnly=False).to_dict()) == False
        self.processor.extraData["forged"] = True
        self.processor.tags.append("forged")
        assert self.processor.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.processor.to_dict()

        for key in data.keys():
            if key != "checksum" and not key.startswith("str"):
                target = Processor(readOnly=False)
                checksum = target.checksum
                truncated = data.copy()
                del truncated[key]

                if target.from_dict(truncated) == False:
                    assert target.checksum == checksum, key

        for key in ["componentName", "processorMaxFrequency", "processorMinFrequency", "processorCurrentFrequency", "processorUsagePercentage", "processorCoreCount", "processorThreadCount", "systemId", "componentType"]:
            truncated = data.copy()
            del truncated[key]
            assert Processor(readOnly=False).from_dict(truncated) == False, key

    def test_security_corrupted_payloads(self):
        checksum = self.processor.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.processor.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.processor.from_bytes(payload) == False

        assert self.processor.checksum == checksum

    def test_security_component_of_another_type_is_refused(self):
        data = self.processor.to_dict() | {"componentType": "forgedComponent"}
        assert self.processor.from_dict(data) == False
        assert self.processor.componentType == "processor"
