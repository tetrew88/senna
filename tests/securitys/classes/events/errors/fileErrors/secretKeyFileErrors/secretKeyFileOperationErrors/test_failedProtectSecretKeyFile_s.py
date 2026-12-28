"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.failedProtectSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedProtectSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedProtectSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedProtectSecretKeyFile
    target = SecretKeyFileTarget()
