"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderCreatedOnDisk import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderCreatedOnDisk_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderCreatedOnDisk

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FolderCreatedOnDisk
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")

            assert FolderTool.create_folder(folderPath) == True
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            evt = FolderCreatedOnDisk(readOnly=False)
            assert evt.set_target_from_folder(targetFolder) == True
            assert FolderTool.is_folder_empty(evt.targetFolderPath) == True

            received = FolderCreatedOnDisk.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == "create"
            assert received.targetFolderSize == targetFolder.folderSize
