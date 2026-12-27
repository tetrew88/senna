"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderSubfolderCount import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetFolderSubfolderCount_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetFolderSubfolderCount

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FailedGetFolderSubfolderCount
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            assert FolderTool.get_folder_subfolder_count(folderPath) == -1

            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = FailedGetFolderSubfolderCount(accessorName="FolderTool", readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True

            received = FailedGetFolderSubfolderCount.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.targetFolderSize == -1
