"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueTimeToLiveResetted
    target = HomeAutomationDeviceValueTarget()
