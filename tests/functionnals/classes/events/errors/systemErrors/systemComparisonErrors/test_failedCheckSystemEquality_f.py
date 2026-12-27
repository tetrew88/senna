"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.failedCheckSystemEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemEquality
    target = SystemTarget()
