"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.failedCheckSecretKeyDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyDiff
    target = SecretKeyTarget()
