"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.systemStockages.mainRam import *
from tests.commons.commonSystemComponentTests_f import *

class Test_mainRam_f(CommonSystemComponentTests_f, unittest.TestCase):
    """
        functional testing class of the MainRam

            heritage:
                CommonSystemComponentTests_f

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
                saved_values_are_kept
                real_computer
    """

    coreClass = MainRam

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
        self.instance = self.mainRam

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
