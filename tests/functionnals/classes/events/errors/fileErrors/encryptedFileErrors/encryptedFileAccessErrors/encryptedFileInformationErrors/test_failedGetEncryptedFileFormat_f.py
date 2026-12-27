"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileFormat import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetEncryptedFileFormat_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetEncryptedFileFormat

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = FailedGetEncryptedFileFormat
    target = EncryptedFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données.bin")
            targetFile = EncryptedFile(filePath=filePath)
            instance = FailedGetEncryptedFileFormat(accessorName="EncryptedFile", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedGetEncryptedFileFormat.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetEncryptedIsAnalyzed == False
            assert received.targetEncryptedFormat == ""
            assert received.targetEncryptedIsValid == False
