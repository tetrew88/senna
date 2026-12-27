"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.failedCheckToolEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckToolEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckToolEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckToolEquality
    target = ToolTarget()
