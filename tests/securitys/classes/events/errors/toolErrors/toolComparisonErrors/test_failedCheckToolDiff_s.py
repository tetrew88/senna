"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.failedCheckToolDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckToolDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckToolDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckToolDiff
    target = ToolTarget()
