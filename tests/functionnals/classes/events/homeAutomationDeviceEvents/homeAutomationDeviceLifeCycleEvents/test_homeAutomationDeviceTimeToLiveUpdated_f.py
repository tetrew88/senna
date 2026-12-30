"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceTimeToLiveUpdated
    target = HomeAutomationDeviceTarget()
