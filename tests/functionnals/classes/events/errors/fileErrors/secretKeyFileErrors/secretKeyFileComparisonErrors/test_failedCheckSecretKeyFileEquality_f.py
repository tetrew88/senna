"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.failedCheckSecretKeyFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSecretKeyFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSecretKeyFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSecretKeyFileEquality
    target = SecretKeyFileTarget()
