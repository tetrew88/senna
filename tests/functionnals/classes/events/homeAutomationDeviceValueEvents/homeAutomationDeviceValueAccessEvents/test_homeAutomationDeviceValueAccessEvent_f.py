"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueAccessEvents.homeAutomationDeviceValueAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueAccessEvent
    target = HomeAutomationDeviceValueTarget()
