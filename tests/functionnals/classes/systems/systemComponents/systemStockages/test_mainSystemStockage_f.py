"""extra import"""
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.systemStockages.mainSystemStockage import *

class Test_mainSystemStockage_f(unittest.TestCase):
    """
        functional testing class of the MainSystemStockage

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
                saved_values_are_kept
                real_computer
    """

    def setUp(self):
        self.directory = FolderTool.get_folder_path(str(Path(__file__).parent))
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(SystemStockageTool, "get_stockage_informations", return_value={"path": "", "name": "test disk", "format": "NTFS", "totalMemory": 1000, "usedMemory": 250, "availableMemory": 750, "usagePercentage": 25.0})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainSystemStockage = MainSystemStockage(
            folderPath=self.directory,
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
        received = self.mainSystemStockage

        for number in range(3):
            received = MainSystemStockage.__init_from_bytes__(received.to_bytes())

        assert received == self.mainSystemStockage
        assert received.checksum == self.mainSystemStockage.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, MainSystemStockage)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = MainSystemStockage.__init_from_dict__(self.mainSystemStockage.to_dict())
        assert self.mainSystemStockage.diff(other) == {}

        other.systemId = 99
        assert other != self.mainSystemStockage
        assert self.mainSystemStockage.diff(other)["systemId"] == {"old": 7, "new": 99}

    def test_scenario_saved_values_are_kept(self):
        savedJson = self.mainSystemStockage.to_json()

        # the computer changed after the save
        self.toolMethod.return_value = {"path": "", "name": "new disk", "format": "NTFS", "totalMemory": 2000, "usedMemory": 500, "availableMemory": 1500, "usagePercentage": 25.5}
        restored = MainSystemStockage.__init_from_json__(savedJson)
        assert restored.componentName == "test disk"
        assert restored.stockageTotalMemory == 1000
        assert restored.stockageUsedMemory == 250
        assert restored.stockageAvailableMemory == 750
        assert restored.stockageUsagePercentage == 25.0
        assert restored.strStockageTotalMemory == "1000 B"
        assert restored.strStockageUsedMemory == "250 B"
        assert restored.strStockageAvailableMemory == "750 B"

        assert restored.refresh() == True
        assert restored.componentName == "new disk"
        assert restored.stockageTotalMemory == 2000
        assert restored.stockageUsedMemory == 500
        assert restored.stockageAvailableMemory == 1500
        assert restored.stockageUsagePercentage == 25.5

    def test_scenario_real_computer(self):
        self.toolMethod.side_effect = None
        mock.patch.stopall()

        realComponent = MainSystemStockage(folderPath=self.directory)
        assert realComponent.isConform == True
        assert realComponent == MainSystemStockage.__init_from_bytes__(realComponent.to_bytes())
