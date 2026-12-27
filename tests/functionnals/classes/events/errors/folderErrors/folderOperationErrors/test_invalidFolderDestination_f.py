"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.invalidFolderDestination import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidFolderDestination_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidFolderDestination

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = InvalidFolderDestination
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")

            assert FolderTool.copy_folder(folderPath, str(Path(folderPath) / "copie")) == False
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = InvalidFolderDestination(readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True
            assert FolderTool.get_folder_file_count(err.targetFolderPath) == 1

            received = InvalidFolderDestination.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == ""
            assert received.targetFolderSize == targetFolder.folderSize
