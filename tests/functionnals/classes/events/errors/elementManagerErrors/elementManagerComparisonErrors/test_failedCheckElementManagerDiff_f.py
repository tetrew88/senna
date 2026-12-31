"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.failedCheckElementManagerDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckElementManagerDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckElementManagerDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckElementManagerDiff
    target = ElementManagerTarget()