"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderRenamed import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderRenamed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderRenamed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FolderRenamed
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            destinationPath = str(Path(directory) / "rapports renommés")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")

            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            assert FolderTool.rename_folder(folderPath, Path(destinationPath).name) == True
            evt = FolderRenamed(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_folder(targetFolder) == True
            assert FolderTool.folder_exists(evt.destinationPath) == True

            received = FolderRenamed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == "rename"
            assert received.destinationPath == destinationPath
            assert received.targetFolderSize == targetFolder.folderSize
