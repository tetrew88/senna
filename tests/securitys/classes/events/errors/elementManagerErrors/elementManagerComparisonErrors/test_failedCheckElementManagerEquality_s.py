"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.failedCheckElementManagerEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckElementManagerEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckElementManagerEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckElementManagerEquality
    target = ElementManagerTarget()