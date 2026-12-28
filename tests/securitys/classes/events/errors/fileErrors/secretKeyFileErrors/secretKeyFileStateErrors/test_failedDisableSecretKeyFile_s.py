"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedDisableSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableSecretKeyFile
    target = SecretKeyFileTarget()
