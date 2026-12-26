"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.processors.processor import *

class Test_processor_f(unittest.TestCase):
    """
        functional testing class of the Processor

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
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

    def test_scenario_transmission_then_clone(self):
        received = self.processor

        for number in range(3):
            received = Processor.__init_from_bytes__(received.to_bytes())

        assert received == self.processor
        assert received.checksum == self.processor.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, Processor)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = Processor.__init_from_dict__(self.processor.to_dict())
        assert self.processor.diff(other) == {}

        other.systemId = 99
        assert other != self.processor
        assert self.processor.diff(other)["systemId"] == {"old": 7, "new": 99}
