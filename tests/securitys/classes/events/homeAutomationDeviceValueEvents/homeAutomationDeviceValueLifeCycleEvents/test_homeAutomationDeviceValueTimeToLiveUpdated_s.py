"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueTimeToLiveUpdated
    target = HomeAutomationDeviceValueTarget()
