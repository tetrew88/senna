"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderProtected import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderProtected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderProtected

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FolderProtected
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")

            with mock.patch.object(Path, "home", return_value=Path(folderPath)):
                assert FolderTool.delete_folder(folderPath, deleteContent=True) == False
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = FolderProtected(readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True
            assert FolderTool.get_folder_file_count(err.targetFolderPath) == 1

            received = FolderProtected.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == ""
            assert received.targetFolderSize == targetFolder.folderSize
