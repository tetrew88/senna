"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedUnregisterSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterSecretKeyFile
    target = SecretKeyFileTarget()
