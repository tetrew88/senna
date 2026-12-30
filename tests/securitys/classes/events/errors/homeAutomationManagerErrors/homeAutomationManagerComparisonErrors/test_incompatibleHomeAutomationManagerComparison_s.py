"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.incompatibleHomeAutomationManagerComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleHomeAutomationManagerComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleHomeAutomationManagerComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleHomeAutomationManagerComparison
    target = HomeAutomationManagerTarget()