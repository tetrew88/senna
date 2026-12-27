"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderListed import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderListed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderListed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FolderListed
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")

            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            assert FolderTool.get_folder_files(folderPath) == [str(Path(targetFolder.folderPath, "data.txt"))]
            evt = FolderListed(accessorName="FolderTool", readOnly=False)
            assert evt.set_target_from_folder(targetFolder) == True

            received = FolderListed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.accessType == "list"
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.targetFolderSize == targetFolder.folderSize
