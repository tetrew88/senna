"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileWritability
    target = SecretKeyFileTarget()
