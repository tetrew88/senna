"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileComparisonEvents.encryptedFileDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileDiffChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real files comparison
    """

    eventClass = EncryptedFileDiffChecked
    target = EncryptedFileTarget()

    def test_scenario_real_files_comparison(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            FileTool.write_file(filePath, '["contenu"]')
            oldFile = EncryptedFile(filePath=filePath)
            FileTool.append_file(filePath, " ajouté")
            newFile = EncryptedFile(filePath=filePath)

            evt = EncryptedFileDiffChecked(readOnly=False)
            assert evt.compare_instances(oldFile, newFile) == True
            assert evt.isEqual == False
            assert evt.differences["fileSize"] == {"old": oldFile.fileSize, "new": newFile.fileSize}
            assert evt.differences["fileChecksum"] == {"old": oldFile.fileChecksum, "new": newFile.fileChecksum}
            assert evt.targetFilePath == oldFile.filePath

            received = EncryptedFileDiffChecked.__init_from_bytes__(evt.to_bytes())
            assert received == evt
