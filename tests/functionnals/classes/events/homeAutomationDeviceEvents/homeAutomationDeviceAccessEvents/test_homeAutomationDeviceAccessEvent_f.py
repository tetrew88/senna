"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceAccessEvents.homeAutomationDeviceAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceAccessEvent
    target = HomeAutomationDeviceTarget()
