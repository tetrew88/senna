"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.failedCheckPersonAccessEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonAccessEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonAccessEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonAccessEquality
    target = PersonAccessTarget()
