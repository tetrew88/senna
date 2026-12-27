"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileWriteErrors.invalidEncryptedFileData import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidEncryptedFileData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidEncryptedFileData

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = InvalidEncryptedFileData
    target = EncryptedFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données.bin")
            targetFile = EncryptedFile(filePath=filePath, readOnly=False)
            assert targetFile.write_content(PNG_CONTENT, FILE_SECRET_KEY) == True
            assert targetFile.write_content("text", FILE_SECRET_KEY) == False

            instance = InvalidEncryptedFileData(readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.fileAction == "write"
            assert instance.targetEncryptedIsAnalyzed == True
            assert instance.targetEncryptedFormat == "SEN1"
