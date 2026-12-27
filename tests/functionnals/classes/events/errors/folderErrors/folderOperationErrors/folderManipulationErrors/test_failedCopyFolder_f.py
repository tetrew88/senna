"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedCopyFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCopyFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCopyFolder

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FailedCopyFolder
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            destinationPath = str(Path(directory) / "rapports renommés")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")
            FolderTool.create_folder(destinationPath)

            assert FolderTool.copy_folder(folderPath, destinationPath) == False
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = FailedCopyFolder(destinationPath=destinationPath, readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True
            assert FolderTool.is_folder_empty(err.destinationPath) == True

            received = FailedCopyFolder.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == "copy"
            assert received.destinationPath == destinationPath
            assert received.targetFolderSize == targetFolder.folderSize
