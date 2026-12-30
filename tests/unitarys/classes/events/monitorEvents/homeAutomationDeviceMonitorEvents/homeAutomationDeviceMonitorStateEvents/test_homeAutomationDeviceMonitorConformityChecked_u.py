"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorConformityChecked
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorConformityChecked, HomeAutomationDeviceMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceMonitorStateEvent",
        "event": "home automation device monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor conformity checked event"
    }
