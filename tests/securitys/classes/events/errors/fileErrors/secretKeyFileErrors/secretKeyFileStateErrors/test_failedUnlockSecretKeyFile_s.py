"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedUnlockSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockSecretKeyFile
    target = SecretKeyFileTarget()
