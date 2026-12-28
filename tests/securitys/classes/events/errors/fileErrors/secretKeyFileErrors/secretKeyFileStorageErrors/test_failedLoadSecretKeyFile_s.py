"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedLoadSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadSecretKeyFile
    target = SecretKeyFileTarget()
