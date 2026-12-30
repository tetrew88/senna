"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerAccessEvents.homeAutomationManagerAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerAccessEvent
    target = HomeAutomationManagerTarget()