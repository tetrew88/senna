"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderAnalyzed import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderAnalyzed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderAnalyzed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FolderAnalyzed
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")

            assert FolderTool.analyze_folder(folderPath) == {"size": 7, "fileCount": 1, "subfolderCount": 0, "contentIsComplete": True}
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            evt = FolderAnalyzed(accessorName="FolderTool", readOnly=False)
            assert evt.set_target_from_folder(targetFolder) == True

            received = FolderAnalyzed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.accessType == "analyze"
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.targetFolderSize == targetFolder.folderSize
            assert received.targetFolderFileCount == FolderTool.get_folder_file_count(folderPath)
