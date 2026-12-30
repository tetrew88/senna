"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.homeAutomationManagerComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerComparisonError
    target = HomeAutomationManagerTarget()