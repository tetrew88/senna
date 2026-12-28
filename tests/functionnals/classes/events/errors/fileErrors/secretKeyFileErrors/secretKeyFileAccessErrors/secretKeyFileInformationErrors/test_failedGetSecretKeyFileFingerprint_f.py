"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileFingerprint import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetSecretKeyFileFingerprint_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetSecretKeyFileFingerprint

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real secret key operation
    """

    eventClass = FailedGetSecretKeyFileFingerprint
    target = SecretKeyFileTarget()

    def test_scenario_real_secret_key_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données.bin")
            targetFile = SecretKeyFile(filePath=filePath)
            instance = FailedGetSecretKeyFileFingerprint(accessorName="SecretKeyFile", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedGetSecretKeyFileFingerprint.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetSecretKeyIsValid == False
            assert received.targetSecretKeyFingerprint == ""
            assert received.targetSecretKeyFileIsProtected == False
