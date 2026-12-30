"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceStateEvent
    target = HomeAutomationDeviceTarget()
