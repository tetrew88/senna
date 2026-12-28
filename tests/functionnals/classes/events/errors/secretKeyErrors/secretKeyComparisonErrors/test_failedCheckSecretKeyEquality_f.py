"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.failedCheckSecretKeyEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSecretKeyEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSecretKeyEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSecretKeyEquality
    target = SecretKeyTarget()
