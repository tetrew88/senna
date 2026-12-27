"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderCopied import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderCopied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderCopied

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FolderCopied
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            destinationPath = str(Path(directory) / "rapports renommés")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")

            assert FolderTool.copy_folder(folderPath, destinationPath) == True
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            evt = FolderCopied(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_folder(targetFolder) == True
            assert FolderTool.analyze_folder(evt.destinationPath) == FolderTool.analyze_folder(evt.targetFolderPath)

            received = FolderCopied.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.folderAction == "copy"
            assert received.destinationPath == destinationPath
            assert received.targetFolderSize == targetFolder.folderSize
