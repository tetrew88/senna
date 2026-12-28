"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedUnlockSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockSecretKeyFile
    target = SecretKeyFileTarget()
