"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedActivateSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateSecretKeyFile
    target = SecretKeyFileTarget()
