"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.incompatibleHomeAutomationManagerComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleHomeAutomationManagerComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleHomeAutomationManagerComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleHomeAutomationManagerComparison
    target = HomeAutomationManagerTarget()