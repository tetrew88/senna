"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceCreated
    target = HomeAutomationDeviceTarget()
