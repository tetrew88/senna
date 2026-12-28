"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedSaveSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveSecretKeyFile
    target = SecretKeyFileTarget()
