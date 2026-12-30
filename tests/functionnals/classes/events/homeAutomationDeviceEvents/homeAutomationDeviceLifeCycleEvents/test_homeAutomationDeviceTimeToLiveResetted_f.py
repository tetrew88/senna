"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceTimeToLiveResetted
    target = HomeAutomationDeviceTarget()
