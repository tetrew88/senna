"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderDiffChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folders comparison
    """

    eventClass = FolderDiffChecked
    target = FolderTarget()

    def test_scenario_real_folders_comparison(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            FolderTool.create_folder(folderPath)
            Path(folderPath, "data.txt").write_bytes(b"contenu")
            oldFolder = Folder(folderPath=folderPath, includeContent=True)
            Path(folderPath, "ajouté.txt").write_bytes(b"nouveau")
            newFolder = Folder(folderPath=folderPath, includeContent=True)

            evt = FolderDiffChecked(readOnly=False)
            assert evt.compare_instances(oldFolder, newFolder) == True
            assert evt.isEqual == False
            assert evt.differences["folderSize"] == {"old": oldFolder.folderSize, "new": newFolder.folderSize}
            assert evt.differences["folderFileCount"] == {"old": oldFolder.folderFileCount, "new": newFolder.folderFileCount}
            assert evt.targetFolderPath == oldFolder.folderPath

            received = FolderDiffChecked.__init_from_bytes__(evt.to_bytes())
            assert received == evt
