"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileRead import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileRead_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileRead

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = ConfigFileRead
    target = ConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.read_file(filePath) == '["contenu"]'
            targetFile = ConfigFile(filePath=filePath)
            evt = ConfigFileRead(accessorName="FileTool", readOnly=False)
            assert evt.set_target_from_file(targetFile) == True

            received = ConfigFileRead.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.accessType == "read"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == targetFile.fileSize
