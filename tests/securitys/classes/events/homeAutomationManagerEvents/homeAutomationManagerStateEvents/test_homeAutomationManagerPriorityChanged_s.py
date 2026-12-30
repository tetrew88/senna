"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerPriorityChanged
    target = HomeAutomationManagerTarget()