"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileReadability
    target = SecretKeyFileTarget()
