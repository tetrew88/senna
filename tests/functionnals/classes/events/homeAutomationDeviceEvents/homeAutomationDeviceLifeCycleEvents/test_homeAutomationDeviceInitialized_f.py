"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceInitialized
    target = HomeAutomationDeviceTarget()
