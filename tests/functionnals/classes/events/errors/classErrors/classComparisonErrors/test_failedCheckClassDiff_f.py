"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.failedCheckClassDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckClassDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckClassDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckClassDiff
    target = MainClassTarget()
