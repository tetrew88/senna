"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerComparisonEvents.homeAutomationManagerDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerDiffChecked
    target = HomeAutomationManagerTarget()