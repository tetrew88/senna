"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.invalidEncryptedFileFormat import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidEncryptedFileFormat_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidEncryptedFileFormat

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = InvalidEncryptedFileFormat
    target = EncryptedFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            # a file in clear, given instead of an encrypted file
            filePath = str(Path(directory) / "données.sen")
            assert BytesFileTool.write_bytes_file(filePath, PNG_CONTENT) == True

            instance = InvalidEncryptedFileFormat(expectedFormat="SEN1", readOnly=False)
            assert instance.set_target_from_file(EncryptedFile(filePath=filePath)) == True
            assert instance.targetEncryptedIsAnalyzed == False
            assert instance.targetEncryptedFormat == ""
            assert instance.targetEncryptedFormat != instance.expectedFormat
