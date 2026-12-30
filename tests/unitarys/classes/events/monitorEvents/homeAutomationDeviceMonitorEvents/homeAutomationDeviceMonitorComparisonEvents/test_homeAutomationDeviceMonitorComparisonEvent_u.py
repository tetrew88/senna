"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorComparisonEvents.homeAutomationDeviceMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HomeAutomationDeviceMonitorComparisonEvent
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorComparisonEvent, HomeAutomationDeviceMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceMonitorComparisonEvent",
        "event": "home automation device monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor comparison event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor comparison event"
    }
