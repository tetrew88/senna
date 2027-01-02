"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.failedCheckPersonEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonEquality
    target = PersonTarget()
