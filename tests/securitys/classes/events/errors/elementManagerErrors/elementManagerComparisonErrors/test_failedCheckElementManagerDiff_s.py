"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.failedCheckElementManagerDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckElementManagerDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckElementManagerDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckElementManagerDiff
    target = ElementManagerTarget()