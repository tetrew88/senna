"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileAnalyzed import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileAnalyzed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileAnalyzed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = EncryptedFileAnalyzed
    target = EncryptedFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données.bin")
            assert EncryptedFileTool.write_encrypted_file(filePath, PNG_CONTENT, FILE_SECRET_KEY) == True
            targetFile = EncryptedFile(filePath=filePath, readOnly=False)
            assert targetFile.analyze(FILE_SECRET_KEY) == True

            instance = EncryptedFileAnalyzed(accessorName="EncryptedFile", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "analyze"
            assert instance.targetEncryptedIsAnalyzed == True
            assert instance.targetEncryptedFormat == "SEN1"
            assert instance.targetEncryptedIsValid == True
