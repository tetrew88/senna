"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.failedCheckSystemComponentDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemComponentDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemComponentDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemComponentDiff
    target = SystemComponentTarget()
