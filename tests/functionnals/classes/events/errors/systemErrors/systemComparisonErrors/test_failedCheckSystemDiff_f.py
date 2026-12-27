"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.failedCheckSystemDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemDiff
    target = SystemTarget()
