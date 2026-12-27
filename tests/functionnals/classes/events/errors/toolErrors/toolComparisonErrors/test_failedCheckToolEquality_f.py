"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.failedCheckToolEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckToolEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckToolEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckToolEquality
    target = ToolTarget()
