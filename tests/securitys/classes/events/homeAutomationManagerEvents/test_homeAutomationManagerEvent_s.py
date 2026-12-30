"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerEvent
    target = HomeAutomationManagerTarget()