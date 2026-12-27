"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedAnalyzeFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAnalyzeFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAnalyzeFolder

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FailedAnalyzeFolder
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")

            assert FolderTool.analyze_folder(folderPath)["contentIsComplete"] == False
            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = FailedAnalyzeFolder(accessorName="FolderTool", readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True

            received = FailedAnalyzeFolder.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "analyze"
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.targetFolderSize == targetFolder.folderSize
            assert received.targetFolderFileCount == -1
