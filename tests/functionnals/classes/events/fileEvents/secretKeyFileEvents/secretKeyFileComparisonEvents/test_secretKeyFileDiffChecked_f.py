"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileComparisonEvents.secretKeyFileDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileDiffChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real files comparison
    """

    eventClass = SecretKeyFileDiffChecked
    target = SecretKeyFileTarget()

    def test_scenario_real_files_comparison(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "clé été.key")
            assert SecretKeyTool.save_secret_key("a" * 64, filePath) == True
            oldFile = SecretKeyFile(filePath=filePath)
            assert SecretKeyTool.save_secret_key("b" * 70, filePath, overwrite=True) == True
            newFile = SecretKeyFile(filePath=filePath)

            evt = SecretKeyFileDiffChecked(readOnly=False)
            assert evt.compare_instances(oldFile, newFile) == True
            assert evt.isEqual == False
            assert evt.differences["fileSize"] == {"old": oldFile.fileSize, "new": newFile.fileSize}
            assert evt.differences["secretKeyFingerprint"] == {"old": oldFile.secretKeyFingerprint, "new": newFile.secretKeyFingerprint}
            assert "fileChecksum" not in evt.differences
            assert "a" * 64 not in evt.to_json() and "b" * 70 not in evt.to_json()
            assert evt.targetFilePath == oldFile.filePath

            received = SecretKeyFileDiffChecked.__init_from_bytes__(evt.to_bytes())
            assert received == evt
