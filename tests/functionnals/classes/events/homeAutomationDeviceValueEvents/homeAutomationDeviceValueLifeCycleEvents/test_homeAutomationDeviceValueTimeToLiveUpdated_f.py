"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueTimeToLiveUpdated
    target = HomeAutomationDeviceValueTarget()
