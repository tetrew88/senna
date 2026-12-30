"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.failedCheckHomeAutomationManagerDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationManagerDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationManagerDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationManagerDiff
    target = HomeAutomationManagerTarget()