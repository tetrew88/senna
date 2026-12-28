"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.failedCheckSecretKeyFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileEquality
    target = SecretKeyFileTarget()
