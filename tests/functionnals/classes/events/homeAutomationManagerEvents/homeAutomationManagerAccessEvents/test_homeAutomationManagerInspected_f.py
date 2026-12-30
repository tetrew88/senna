"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerAccessEvents.homeAutomationManagerInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerInspected
    target = HomeAutomationManagerTarget()