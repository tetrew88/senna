"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.failedCheckModEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckModEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckModEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckModEquality
    target = ModTarget()
