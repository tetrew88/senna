"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileProtection import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileProtection_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileProtection

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileProtection
    target = SecretKeyFileTarget()
