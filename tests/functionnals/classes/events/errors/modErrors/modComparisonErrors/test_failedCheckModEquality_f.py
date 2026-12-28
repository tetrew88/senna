"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.failedCheckModEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckModEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckModEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckModEquality
    target = ModTarget()
