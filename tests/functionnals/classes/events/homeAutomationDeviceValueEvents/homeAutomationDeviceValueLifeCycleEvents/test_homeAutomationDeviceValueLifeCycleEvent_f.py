"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueLifeCycleEvent
    target = HomeAutomationDeviceValueTarget()
