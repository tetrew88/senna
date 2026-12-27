"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.failedCheckToolDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckToolDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckToolDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckToolDiff
    target = ToolTarget()
