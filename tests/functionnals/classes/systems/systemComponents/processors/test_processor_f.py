"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.processors.processor import *
from tests.commons.commonSystemComponentTests_f import *

class Test_processor_f(CommonSystemComponentTests_f, unittest.TestCase):
    """
        functional testing class of the Processor

            heritage:
                CommonSystemComponentTests_f

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
    """

    coreClass = Processor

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
        self.instance = self.processor
