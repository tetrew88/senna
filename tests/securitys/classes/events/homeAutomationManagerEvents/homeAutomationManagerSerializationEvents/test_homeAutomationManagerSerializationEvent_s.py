"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerSerializationEvents.homeAutomationManagerSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerSerializationEvent
    target = HomeAutomationManagerTarget()