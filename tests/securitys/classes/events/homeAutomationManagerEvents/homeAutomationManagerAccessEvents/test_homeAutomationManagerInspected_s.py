"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerAccessEvents.homeAutomationManagerInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerInspected
    target = HomeAutomationManagerTarget()