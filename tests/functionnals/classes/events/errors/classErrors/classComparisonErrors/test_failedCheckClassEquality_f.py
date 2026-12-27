"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.failedCheckClassEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckClassEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckClassEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckClassEquality
    target = MainClassTarget()
