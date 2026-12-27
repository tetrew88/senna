"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.systems.systemComponents.systemStockages.systemStockage import *
from tests.commons.commonSystemComponentTests_f import *

class Test_systemStockage_f(CommonSystemComponentTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockage

            heritage:
                CommonSystemComponentTests_f

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
                follow_a_folder_on_the_disk
    """

    coreClass = SystemStockage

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
        self.instance = self.systemStockage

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
