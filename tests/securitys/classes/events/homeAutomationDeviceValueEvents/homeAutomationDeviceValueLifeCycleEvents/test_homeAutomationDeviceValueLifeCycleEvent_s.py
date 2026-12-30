"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueLifeCycleEvent
    target = HomeAutomationDeviceValueTarget()
