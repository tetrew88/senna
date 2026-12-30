"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceTimeToLiveResetted
    target = HomeAutomationDeviceTarget()
