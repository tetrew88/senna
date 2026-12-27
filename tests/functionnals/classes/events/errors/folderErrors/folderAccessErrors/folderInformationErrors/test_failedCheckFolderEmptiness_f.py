"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderEmptiness import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckFolderEmptiness_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckFolderEmptiness

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real folder operation
    """

    eventClass = FailedCheckFolderEmptiness
    target = FolderTarget()

    def test_scenario_real_folder_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            folderPath = str(Path(directory) / "rapports été")
            assert FolderTool.is_folder_empty(folderPath) == False

            targetFolder = Folder(folderPath=folderPath, includeContent=True)
            err = FailedCheckFolderEmptiness(accessorName="FolderTool", readOnly=False)
            assert err.set_target_from_folder(targetFolder) == True

            received = FailedCheckFolderEmptiness.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "check"
            assert received.targetFolderPath == targetFolder.folderPath
            assert received.targetFolderSize == -1
