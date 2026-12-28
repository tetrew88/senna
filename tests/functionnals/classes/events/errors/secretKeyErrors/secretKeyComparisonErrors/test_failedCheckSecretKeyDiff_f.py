"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.failedCheckSecretKeyDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSecretKeyDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSecretKeyDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSecretKeyDiff
    target = SecretKeyTarget()
