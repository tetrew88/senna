"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceCloned
    target = HomeAutomationDeviceTarget()
