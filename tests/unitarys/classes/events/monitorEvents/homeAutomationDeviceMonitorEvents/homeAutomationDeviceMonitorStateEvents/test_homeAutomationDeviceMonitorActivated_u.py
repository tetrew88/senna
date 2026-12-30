"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorActivated
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorActivated, HomeAutomationDeviceMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceMonitorStateEvent",
        "event": "home automation device monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor activated event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor activated event"
    }
