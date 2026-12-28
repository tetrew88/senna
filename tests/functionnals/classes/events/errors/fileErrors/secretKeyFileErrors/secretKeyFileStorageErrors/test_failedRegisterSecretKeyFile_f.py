"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedRegisterSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterSecretKeyFile
    target = SecretKeyFileTarget()
