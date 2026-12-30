"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorComparisonEvents.homeAutomationDeviceMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = HomeAutomationDeviceMonitorEqualityChecked
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorEqualityChecked, HomeAutomationDeviceMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceMonitorComparisonEvent",
        "event": "home automation device monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor equality checked event"
    }
