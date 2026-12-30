"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceLifeCycleEvent
    target = HomeAutomationDeviceTarget()
