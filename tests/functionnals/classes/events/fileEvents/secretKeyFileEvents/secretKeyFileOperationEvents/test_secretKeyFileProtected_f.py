"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileProtected import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileProtected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileProtected

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real secret key operation
    """

    eventClass = SecretKeyFileProtected
    target = SecretKeyFileTarget()

    def test_scenario_real_secret_key_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "clé été.key")
            assert FileTool.write_file(filePath, "a" * 64) == True
            targetFile = SecretKeyFile(filePath=filePath, readOnly=False)
            assert targetFile.protect() == True

            instance = SecretKeyFileProtected(readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.fileAction == "protect"
            assert instance.targetSecretKeyIsValid == True
            assert instance.targetSecretKeyFingerprint == targetFile.secretKeyFingerprint
            assert instance.targetSecretKeyFileIsProtected == True
            assert "a" * 64 not in instance.to_json()
