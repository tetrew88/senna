"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueStateEvent
    target = HomeAutomationDeviceValueTarget()
