"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderFileCount import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetFolderFileCount_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetFolderFileCount

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FailedGetFolderFileCount
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            assert FolderTool.get_folder_file_count(folderPath) == -1

            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = FailedGetFolderFileCount(accessorName="FolderTool", readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True

            received = FailedGetFolderFileCount.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.targetFolderSize == -1
