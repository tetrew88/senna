"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedUnregisterSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterSecretKeyFile
    target = SecretKeyFileTarget()
