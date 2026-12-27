"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.failedCheckSystemEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemEquality
    target = SystemTarget()
