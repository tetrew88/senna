"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerPriorityChanged
    target = HomeAutomationManagerTarget()