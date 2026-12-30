"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.failedCheckHomeAutomationManagerEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationManagerEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationManagerEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationManagerEquality
    target = HomeAutomationManagerTarget()