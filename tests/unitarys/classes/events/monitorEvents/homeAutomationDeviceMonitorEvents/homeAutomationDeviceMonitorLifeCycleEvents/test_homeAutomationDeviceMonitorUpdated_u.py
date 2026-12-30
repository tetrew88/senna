"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorUpdated
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorUpdated, HomeAutomationDeviceMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleEvent",
        "event": "home automation device monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor updated event"
    }
