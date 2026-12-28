"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.failedInspectSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectSecretKeyFile
    target = SecretKeyFileTarget()
