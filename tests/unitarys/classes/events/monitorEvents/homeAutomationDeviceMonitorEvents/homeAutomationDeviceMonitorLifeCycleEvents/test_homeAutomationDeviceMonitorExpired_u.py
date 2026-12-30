"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorExpired
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorExpired, HomeAutomationDeviceMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleEvent",
        "event": "home automation device monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor expired event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor expired event"
    }
