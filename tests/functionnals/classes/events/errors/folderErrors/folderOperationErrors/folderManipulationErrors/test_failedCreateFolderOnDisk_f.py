"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedCreateFolderOnDisk import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateFolderOnDisk_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateFolderOnDisk

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FailedCreateFolderOnDisk
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "missing" / "rapports été")

            assert FolderTool.create_folder(folderPath) == False
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = FailedCreateFolderOnDisk(readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True

            received = FailedCreateFolderOnDisk.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == "create"
            assert received.targetFolderSize == targetFolder.folderSize
