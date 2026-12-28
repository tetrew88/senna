"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileExecutability
    target = SecretKeyFileTarget()
