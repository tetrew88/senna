"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceAccessEvents.homeAutomationDeviceAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceAccessEvent
    target = HomeAutomationDeviceTarget()
