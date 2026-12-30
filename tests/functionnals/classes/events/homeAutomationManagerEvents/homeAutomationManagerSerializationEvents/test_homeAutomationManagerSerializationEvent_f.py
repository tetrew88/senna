"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerSerializationEvents.homeAutomationManagerSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerSerializationEvent
    target = HomeAutomationManagerTarget()