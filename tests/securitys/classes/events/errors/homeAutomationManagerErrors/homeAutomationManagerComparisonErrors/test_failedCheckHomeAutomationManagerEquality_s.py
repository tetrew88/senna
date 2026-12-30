"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.failedCheckHomeAutomationManagerEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationManagerEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationManagerEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationManagerEquality
    target = HomeAutomationManagerTarget()