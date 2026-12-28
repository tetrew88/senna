"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.failedCheckApplicationEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckApplicationEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckApplicationEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckApplicationEquality
    target = ApplicationTarget()
