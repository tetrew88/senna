"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.failedCheckSystemComponentDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemComponentDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemComponentDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemComponentDiff
    target = SystemComponentTarget()
