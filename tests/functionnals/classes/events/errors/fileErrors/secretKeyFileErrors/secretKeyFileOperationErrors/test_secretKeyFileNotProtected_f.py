"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileNotProtected import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileNotProtected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileNotProtected

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real secret key operation
    """

    eventClass = SecretKeyFileNotProtected
    target = SecretKeyFileTarget()

    def test_scenario_real_secret_key_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "clé été.key")
            targetFile = SecretKeyFile(filePath=filePath, readOnly=False)
            assert targetFile.create_secret_key() == True
            with mock.patch.object(SecretKeyTool, "is_secret_key_file_protected", return_value=False):
                assert targetFile.refresh() == True
            assert targetFile.secretKeyFileIsProtected == False

            instance = SecretKeyFileNotProtected(readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.fileAction == "protect"
            assert instance.targetSecretKeyIsValid == True
            assert instance.targetSecretKeyFingerprint == targetFile.secretKeyFingerprint
