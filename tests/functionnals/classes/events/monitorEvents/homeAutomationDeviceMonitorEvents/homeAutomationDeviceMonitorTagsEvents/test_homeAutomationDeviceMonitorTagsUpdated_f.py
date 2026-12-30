"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorTagsEvents.homeAutomationDeviceMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorTagsUpdated
    target = HomeAutomationDeviceMonitorTarget()
