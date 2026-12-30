"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueTimeToLiveResetted
    target = HomeAutomationDeviceValueTarget()
