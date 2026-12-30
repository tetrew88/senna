"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorPriorityChanged
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorPriorityChanged, HomeAutomationDeviceMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "homeAutomationDeviceMonitorStateEvent",
        "event": "home automation device monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor priority changed event"
    }
