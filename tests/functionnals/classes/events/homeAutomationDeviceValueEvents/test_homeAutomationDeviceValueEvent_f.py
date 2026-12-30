"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueEvent
    target = HomeAutomationDeviceValueTarget()
