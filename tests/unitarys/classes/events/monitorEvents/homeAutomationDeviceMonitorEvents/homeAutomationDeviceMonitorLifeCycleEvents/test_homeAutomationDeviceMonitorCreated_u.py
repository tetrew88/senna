"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorCreated
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorCreated, HomeAutomationDeviceMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleEvent",
        "event": "home automation device monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor created event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor created event"
    }
