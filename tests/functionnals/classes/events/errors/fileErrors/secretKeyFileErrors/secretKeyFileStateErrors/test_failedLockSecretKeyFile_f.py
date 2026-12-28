"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedLockSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockSecretKeyFile
    target = SecretKeyFileTarget()
