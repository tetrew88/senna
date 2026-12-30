"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceTimeToLiveUpdated
    target = HomeAutomationDeviceTarget()
