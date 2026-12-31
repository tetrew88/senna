"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.failedCheckElementManagerEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckElementManagerEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckElementManagerEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckElementManagerEquality
    target = ElementManagerTarget()