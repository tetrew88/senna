"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerStateChanged
    target = HomeAutomationManagerTarget()