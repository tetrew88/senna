"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.failedCheckPersonEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonEquality
    target = PersonTarget()
