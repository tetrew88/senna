"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedRenameFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRenameFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRenameFolder

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FailedRenameFolder
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            destinationPath = str(Path(directory) / "sous" / "dossier")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")

            assert FolderTool.rename_folder(folderPath, "sous/dossier") == False
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = FailedRenameFolder(destinationPath=destinationPath, readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True
            assert FolderTool.folder_exists(err.targetFolderPath) == True

            received = FailedRenameFolder.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == "rename"
            assert received.destinationPath == destinationPath
            assert received.targetFolderSize == targetFolder.folderSize
