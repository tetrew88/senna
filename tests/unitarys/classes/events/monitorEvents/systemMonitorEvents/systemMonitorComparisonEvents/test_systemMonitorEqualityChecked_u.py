"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorComparisonEvents.systemMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_systemMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = SystemMonitorEqualityChecked
    target = SystemMonitorTarget()
    mothers = (MonitorEqualityChecked, SystemMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemMonitorComparisonEvent",
        "event": "system monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a system monitor equality checked event"
    }
