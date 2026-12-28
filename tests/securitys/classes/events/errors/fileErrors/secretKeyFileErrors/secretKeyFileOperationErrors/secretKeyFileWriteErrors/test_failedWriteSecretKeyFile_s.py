"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileWriteErrors.failedWriteSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteSecretKeyFile
    target = SecretKeyFileTarget()
