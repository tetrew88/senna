"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceStateEvent
    target = HomeAutomationDeviceTarget()
