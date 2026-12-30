"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorTagsEvents.homeAutomationDeviceMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorTagsEvent
    target = HomeAutomationDeviceMonitorTarget()
