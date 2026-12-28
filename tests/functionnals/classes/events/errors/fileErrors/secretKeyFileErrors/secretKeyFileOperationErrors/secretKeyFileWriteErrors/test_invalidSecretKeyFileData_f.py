"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileWriteErrors.invalidSecretKeyFileData import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidSecretKeyFileData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidSecretKeyFileData

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real secret key operation
    """

    eventClass = InvalidSecretKeyFileData
    target = SecretKeyFileTarget()

    def test_scenario_real_secret_key_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "clé été.key")
            targetFile = SecretKeyFile(filePath=filePath, readOnly=False)
            assert targetFile.write_secret_key(SecretKey(secretKeyValue="too short")) == False

            instance = InvalidSecretKeyFileData(readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.fileAction == "write"
            assert instance.targetSecretKeyIsValid == False
            assert instance.targetSecretKeyFingerprint == ""
