"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceLifeCycleEvent
    target = HomeAutomationDeviceTarget()
