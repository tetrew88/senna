"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerComparisonEvents.homeAutomationManagerEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerEqualityChecked
    target = HomeAutomationManagerTarget()