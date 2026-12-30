"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueStateEvent
    target = HomeAutomationDeviceValueTarget()
