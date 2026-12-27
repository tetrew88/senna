"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.invalidBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidBytesLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = InvalidBytesLogFile
    target = BytesLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert BytesLogFileTool.append_log_entry(filePath, "démarrage".encode(BYTES_ENCODING), level="INFO") == True
            assert FileTool.append_file(filePath, "ligne abîmée\n") == True
            targetFile = BytesLogFile(filePath=filePath)
            assert targetFile.fileExists == True
            assert targetFile.logIsValid == False

            instance = InvalidBytesLogFile(accessorName="BytesLogFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetLogIsValid == False
            assert instance.targetLogDamagedLineCount == 1
