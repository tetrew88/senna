"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.failedCheckPersonAccessEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonAccessEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonAccessEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonAccessEquality
    target = PersonAccessTarget()
