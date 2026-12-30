"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerStateEvent
    target = HomeAutomationManagerTarget()