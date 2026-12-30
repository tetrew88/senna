"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceEvent
    target = HomeAutomationDeviceTarget()
