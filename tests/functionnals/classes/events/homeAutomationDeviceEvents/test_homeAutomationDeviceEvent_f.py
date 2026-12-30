"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceEvent
    target = HomeAutomationDeviceTarget()
