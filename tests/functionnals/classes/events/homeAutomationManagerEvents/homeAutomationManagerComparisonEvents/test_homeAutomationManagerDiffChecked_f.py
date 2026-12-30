"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerComparisonEvents.homeAutomationManagerDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerDiffChecked
    target = HomeAutomationManagerTarget()