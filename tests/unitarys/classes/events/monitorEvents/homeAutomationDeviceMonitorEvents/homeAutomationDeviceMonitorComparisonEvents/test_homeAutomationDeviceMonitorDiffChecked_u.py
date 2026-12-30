"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorComparisonEvents.homeAutomationDeviceMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = HomeAutomationDeviceMonitorDiffChecked
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorDiffChecked, HomeAutomationDeviceMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceMonitorComparisonEvent",
        "event": "home automation device monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor diff checked event"
    }
