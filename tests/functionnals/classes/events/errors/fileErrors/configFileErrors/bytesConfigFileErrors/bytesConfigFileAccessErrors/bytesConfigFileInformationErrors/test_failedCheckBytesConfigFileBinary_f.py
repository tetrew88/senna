"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileBinary import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesConfigFileBinary_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesConfigFileBinary

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = FailedCheckBytesConfigFileBinary
    target = BytesConfigFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            targetFile = BytesConfigFile(filePath=filePath)
            instance = FailedCheckBytesConfigFileBinary(accessorName="BytesFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedCheckBytesConfigFileBinary.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetBytesIsAnalyzed == False
            assert received.targetBytesIsBinary == False
