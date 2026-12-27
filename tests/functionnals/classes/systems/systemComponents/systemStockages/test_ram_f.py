"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.systemStockages.ram import *
from tests.commons.commonSystemComponentTests_f import *

class Test_ram_f(CommonSystemComponentTests_f, unittest.TestCase):
    """
        functional testing class of the Ram

            heritage:
                CommonSystemComponentTests_f

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
    """

    coreClass = Ram

    def setUp(self):
        self.ram = Ram(
            componentName="ram",
            stockageTotalMemory=1000,
            stockageUsedMemory=250,
            stockageAvailableMemory=750,
            stockageUsagePercentage=25.0,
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
        self.instance = self.ram
