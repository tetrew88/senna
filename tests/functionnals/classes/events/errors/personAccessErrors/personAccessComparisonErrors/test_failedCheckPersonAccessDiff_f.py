"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.failedCheckPersonAccessDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonAccessDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonAccessDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonAccessDiff
    target = PersonAccessTarget()
