"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileDiffChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real files comparison
    """

    eventClass = JsonConfigFileDiffChecked
    target = JsonConfigFileTarget()

    def test_scenario_real_files_comparison(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            FileTool.write_file(filePath, '["contenu"]')
            oldFile = JsonConfigFile(filePath=filePath)
            FileTool.append_file(filePath, " ajouté")
            newFile = JsonConfigFile(filePath=filePath)

            evt = JsonConfigFileDiffChecked(readOnly=False)
            assert evt.compare_instances(oldFile, newFile) == True
            assert evt.isEqual == False
            assert evt.differences["fileSize"] == {"old": oldFile.fileSize, "new": newFile.fileSize}
            assert evt.differences["fileChecksum"] == {"old": oldFile.fileChecksum, "new": newFile.fileChecksum}
            assert evt.targetFilePath == oldFile.filePath

            received = JsonConfigFileDiffChecked.__init_from_bytes__(evt.to_bytes())
            assert received == evt
