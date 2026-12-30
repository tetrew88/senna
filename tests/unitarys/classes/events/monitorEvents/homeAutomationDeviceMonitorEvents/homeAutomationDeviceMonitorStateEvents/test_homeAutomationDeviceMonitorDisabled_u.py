"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorDisabled
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorDisabled, HomeAutomationDeviceMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceMonitorStateEvent",
        "event": "home automation device monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor disabled event"
    }
