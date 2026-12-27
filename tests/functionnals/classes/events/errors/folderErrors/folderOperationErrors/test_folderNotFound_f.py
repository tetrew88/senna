"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderNotFound

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FolderNotFound
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")

            assert FolderTool.folder_exists(folderPath) == False
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = FolderNotFound(readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True

            received = FolderNotFound.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == ""
            assert received.targetFolderSize == targetFolder.folderSize
