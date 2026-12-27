"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileDiffChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real files comparison
    """

    eventClass = FileDiffChecked
    target = FileTarget()

    def test_scenario_real_files_comparison(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")
            FileTool.write_file(filePath, "contenu")
            oldFile = File(filePath=filePath)
            FileTool.append_file(filePath, " ajouté")
            newFile = File(filePath=filePath)

            evt = FileDiffChecked(readOnly=False)
            assert evt.compare_instances(oldFile, newFile) == True
            assert evt.isEqual == False
            assert evt.differences["fileSize"] == {"old": oldFile.fileSize, "new": newFile.fileSize}
            assert evt.differences["fileChecksum"] == {"old": oldFile.fileChecksum, "new": newFile.fileChecksum}
            assert evt.targetFilePath == oldFile.filePath

            received = FileDiffChecked.__init_from_bytes__(evt.to_bytes())
            assert received == evt
