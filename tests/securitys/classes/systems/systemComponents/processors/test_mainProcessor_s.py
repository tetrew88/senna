"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.processors.mainProcessor import *

class Test_mainProcessor_s(unittest.TestCase):
    """
        security testing class of the MainProcessor

            test scenarios:
                locked_component_can_not_be_changed
                missing_key_changes_nothing
                corrupted_payloads
                component_of_another_type_is_refused
    """

    def setUp(self):
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(ProcessorTool, "get_processor_informations", return_value={"name": "test processor", "maxFrequency": 4200.0, "minFrequency": 800.0, "currentFrequency": 3600.0, "usagePercentage": 12.5, "coreCount": 8, "threadCount": 16})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainProcessor = MainProcessor(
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
        self.mainProcessor.lock()
        checksum = self.mainProcessor.checksum

        for attributeName, forgedValue in [
            ("systemId", 8),
            ("componentName", "test processor"),
            ("processorMaxFrequency", 4200.0),
            ("processorMinFrequency", 800.0),
            ("processorCurrentFrequency", 3600.0),
            ("processorUsagePercentage", 12.5),
            ("processorCoreCount", 8),
            ("processorThreadCount", 16),
            ("componentType", "forged"),
            ("description", "forged"),
            ("readOnly", False)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.mainProcessor, attributeName, forgedValue)

        assert self.mainProcessor.update({"systemId": 666, "readOnly": False}) == False
        assert self.mainProcessor.from_dict(MainProcessor(readOnly=False).to_dict()) == False
        self.mainProcessor.extraData["forged"] = True
        self.mainProcessor.tags.append("forged")
        assert self.mainProcessor.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.mainProcessor.to_dict()

        for key in data.keys():
            if key != "checksum" and not key.startswith("str"):
                target = MainProcessor(readOnly=False)
                checksum = target.checksum
                truncated = data.copy()
                del truncated[key]

                if target.from_dict(truncated) == False:
                    assert target.checksum == checksum, key

        for key in ["systemId", "componentName", "processorMaxFrequency", "processorMinFrequency", "processorCurrentFrequency", "processorUsagePercentage", "processorCoreCount", "processorThreadCount", "componentType"]:
            truncated = data.copy()
            del truncated[key]
            assert MainProcessor(readOnly=False).from_dict(truncated) == False, key

    def test_security_corrupted_payloads(self):
        checksum = self.mainProcessor.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.mainProcessor.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.mainProcessor.from_bytes(payload) == False

        assert self.mainProcessor.checksum == checksum

    def test_security_component_of_another_type_is_refused(self):
        data = self.mainProcessor.to_dict() | {"componentType": "forgedComponent"}
        assert self.mainProcessor.from_dict(data) == False
        assert self.mainProcessor.componentType == "mainProcessor"
