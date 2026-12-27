"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.failedCheckClassDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckClassDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckClassDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckClassDiff
    target = MainClassTarget()
