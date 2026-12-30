"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorLocked
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorLocked, HomeAutomationDeviceMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceMonitorStateEvent",
        "event": "home automation device monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor locked event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor locked event"
    }
