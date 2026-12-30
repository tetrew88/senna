"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorTagsEvents.homeAutomationDeviceMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorTagAdded
    target = HomeAutomationDeviceMonitorTarget()
