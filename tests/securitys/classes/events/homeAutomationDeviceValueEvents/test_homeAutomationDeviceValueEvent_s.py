"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueEvent
    target = HomeAutomationDeviceValueTarget()
