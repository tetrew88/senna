"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.failedCheckSecretKeyEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyEquality
    target = SecretKeyTarget()
