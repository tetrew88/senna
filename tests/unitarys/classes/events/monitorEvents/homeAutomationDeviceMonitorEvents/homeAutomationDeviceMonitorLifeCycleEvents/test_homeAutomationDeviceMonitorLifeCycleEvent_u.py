"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorLifeCycleEvent
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorLifeCycleEvent, HomeAutomationDeviceMonitorEvent)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleEvent",
        "event": "home automation device monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor life cycle event"
    }
