"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.systemStockages.mainRam import *

class Test_mainRam_f(unittest.TestCase):
    """
        functional testing class of the MainRam

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
                saved_values_are_kept
                real_computer
    """

    def setUp(self):
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(RamTool, "get_ram_informations", return_value={"totalMemory": 1000, "usedMemory": 250, "availableMemory": 750, "usagePercentage": 25.0})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainRam = MainRam(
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
        received = self.mainRam

        for number in range(3):
            received = MainRam.__init_from_bytes__(received.to_bytes())

        assert received == self.mainRam
        assert received.checksum == self.mainRam.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, MainRam)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = MainRam.__init_from_dict__(self.mainRam.to_dict())
        assert self.mainRam.diff(other) == {}

        other.systemId = 99
        assert other != self.mainRam
        assert self.mainRam.diff(other)["systemId"] == {"old": 7, "new": 99}

    def test_scenario_saved_values_are_kept(self):
        savedJson = self.mainRam.to_json()

        # the computer changed after the save
        self.toolMethod.return_value = {"totalMemory": 2000, "usedMemory": 500, "availableMemory": 1500, "usagePercentage": 25.5}
        restored = MainRam.__init_from_json__(savedJson)
        assert restored.componentName == "ram"
        assert restored.stockageTotalMemory == 1000
        assert restored.stockageUsedMemory == 250
        assert restored.stockageAvailableMemory == 750
        assert restored.stockageUsagePercentage == 25.0
        assert restored.strStockageTotalMemory == "1000 B"
        assert restored.strStockageUsedMemory == "250 B"
        assert restored.strStockageAvailableMemory == "750 B"

        assert restored.refresh() == True
        assert restored.componentName == "ram"
        assert restored.stockageTotalMemory == 2000
        assert restored.stockageUsedMemory == 500
        assert restored.stockageAvailableMemory == 1500
        assert restored.stockageUsagePercentage == 25.5

    def test_scenario_real_computer(self):
        self.toolMethod.side_effect = None
        mock.patch.stopall()

        realComponent = MainRam()
        assert realComponent.isConform == True
        assert realComponent == MainRam.__init_from_bytes__(realComponent.to_bytes())
