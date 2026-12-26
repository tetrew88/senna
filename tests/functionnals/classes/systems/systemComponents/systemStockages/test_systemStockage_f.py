"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.systems.systemComponents.systemStockages.systemStockage import *

class Test_systemStockage_f(unittest.TestCase):
    """
        functional testing class of the SystemStockage

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
                follow_a_folder_on_the_disk
    """

    def setUp(self):
        self.directory = FolderTool.get_folder_path(str(Path(__file__).parent))

        self.systemStockage = SystemStockage(
            folderPath=self.directory,
            componentName="test disk",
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
        received = self.systemStockage

        for number in range(3):
            received = SystemStockage.__init_from_bytes__(received.to_bytes())

        assert received == self.systemStockage
        assert received.checksum == self.systemStockage.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, SystemStockage)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = SystemStockage.__init_from_dict__(self.systemStockage.to_dict())
        assert self.systemStockage.diff(other) == {}

        other.systemId = 99
        assert other != self.systemStockage
        assert self.systemStockage.diff(other)["systemId"] == {"old": 7, "new": 99}

    def test_scenario_follow_a_folder_on_the_disk(self):
        with tempfile.TemporaryDirectory() as directory:
            stockage = SystemStockage(folderPath=directory, includeContent=True, readOnly=False)
            assert stockage.folderIsEmpty == True

            Path(directory, "report.txt").write_bytes(b"12345")
            assert stockage.refresh() == True
            assert stockage.folderFileCount == 1
            assert stockage.folderSize == 5

        # folder deleted: the class stays usable
        assert stockage.refresh() == True
        assert stockage.folderExists == False
        assert stockage.isConform == True
