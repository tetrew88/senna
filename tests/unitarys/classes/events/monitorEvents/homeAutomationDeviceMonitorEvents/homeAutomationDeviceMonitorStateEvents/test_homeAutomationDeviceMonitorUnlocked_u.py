"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorUnlocked
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorUnlocked, HomeAutomationDeviceMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceMonitorStateEvent",
        "event": "home automation device monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor unlocked event"
    }
