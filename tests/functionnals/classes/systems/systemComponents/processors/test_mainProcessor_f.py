"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.processors.mainProcessor import *

class Test_mainProcessor_f(unittest.TestCase):
    """
        functional testing class of the MainProcessor

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
                saved_values_are_kept
                real_computer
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

    def test_scenario_transmission_then_clone(self):
        received = self.mainProcessor

        for number in range(3):
            received = MainProcessor.__init_from_bytes__(received.to_bytes())

        assert received == self.mainProcessor
        assert received.checksum == self.mainProcessor.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, MainProcessor)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = MainProcessor.__init_from_dict__(self.mainProcessor.to_dict())
        assert self.mainProcessor.diff(other) == {}

        other.systemId = 99
        assert other != self.mainProcessor
        assert self.mainProcessor.diff(other)["systemId"] == {"old": 7, "new": 99}

    def test_scenario_saved_values_are_kept(self):
        savedJson = self.mainProcessor.to_json()

        # the computer changed after the save
        self.toolMethod.return_value = {"name": "new processor", "maxFrequency": 5000.0, "minFrequency": 900.0, "currentFrequency": 4000.0, "usagePercentage": 50.0, "coreCount": 12, "threadCount": 24}
        restored = MainProcessor.__init_from_json__(savedJson)
        assert restored.componentName == "test processor"
        assert restored.processorMaxFrequency == 4200.0
        assert restored.processorMinFrequency == 800.0
        assert restored.processorCurrentFrequency == 3600.0
        assert restored.processorUsagePercentage == 12.5
        assert restored.processorCoreCount == 8
        assert restored.processorThreadCount == 16

        assert restored.refresh() == True
        assert restored.componentName == "new processor"
        assert restored.processorMaxFrequency == 5000.0
        assert restored.processorMinFrequency == 900.0
        assert restored.processorCurrentFrequency == 4000.0
        assert restored.processorUsagePercentage == 50.0
        assert restored.processorCoreCount == 12
        assert restored.processorThreadCount == 24

    def test_scenario_real_computer(self):
        self.toolMethod.side_effect = None
        mock.patch.stopall()

        realComponent = MainProcessor()
        assert realComponent.isConform == True
        assert realComponent == MainProcessor.__init_from_bytes__(realComponent.to_bytes())
