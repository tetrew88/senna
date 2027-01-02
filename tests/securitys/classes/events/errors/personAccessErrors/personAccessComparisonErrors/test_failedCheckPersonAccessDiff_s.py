"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.failedCheckPersonAccessDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonAccessDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonAccessDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonAccessDiff
    target = PersonAccessTarget()
