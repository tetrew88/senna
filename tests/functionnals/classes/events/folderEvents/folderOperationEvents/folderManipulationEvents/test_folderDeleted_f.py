"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderDeleted import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderDeleted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderDeleted

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FolderDeleted
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")

            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            assert FolderTool.delete_folder(folderPath, deleteContent=True) == True
            evt = FolderDeleted(readOnly=False)
            assert evt.set_target_from_folder(targetFolder) == True
            assert FolderTool.folder_exists(evt.targetFolderPath) == False

            received = FolderDeleted.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == "delete"
            assert received.targetFolderSize == targetFolder.folderSize
