"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.systemStockages.ram import *

class Test_ram_f(unittest.TestCase):
    """
        functional testing class of the Ram

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
    """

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

    def test_scenario_transmission_then_clone(self):
        received = self.ram

        for number in range(3):
            received = Ram.__init_from_bytes__(received.to_bytes())

        assert received == self.ram
        assert received.checksum == self.ram.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, Ram)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = Ram.__init_from_dict__(self.ram.to_dict())
        assert self.ram.diff(other) == {}

        other.systemId = 99
        assert other != self.ram
        assert self.ram.diff(other)["systemId"] == {"old": 7, "new": 99}
