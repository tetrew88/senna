"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.homeAutomationManagerComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerComparisonError
    target = HomeAutomationManagerTarget()