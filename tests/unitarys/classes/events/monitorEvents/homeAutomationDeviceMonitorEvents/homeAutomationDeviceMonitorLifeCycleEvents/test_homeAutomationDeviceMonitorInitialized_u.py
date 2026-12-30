"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorInitialized
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorInitialized, HomeAutomationDeviceMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleEvent",
        "event": "home automation device monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor initialized event"
    }
