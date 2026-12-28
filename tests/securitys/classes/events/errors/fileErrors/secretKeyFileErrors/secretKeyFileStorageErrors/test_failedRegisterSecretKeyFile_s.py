"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedRegisterSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterSecretKeyFile
    target = SecretKeyFileTarget()
