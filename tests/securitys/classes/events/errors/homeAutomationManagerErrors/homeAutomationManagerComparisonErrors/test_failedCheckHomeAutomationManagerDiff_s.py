"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.failedCheckHomeAutomationManagerDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationManagerDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationManagerDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationManagerDiff
    target = HomeAutomationManagerTarget()