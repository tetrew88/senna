"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorComparisonEvents.processMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_processMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ProcessMonitorEqualityChecked
    target = ProcessMonitorTarget()
    mothers = (MonitorEqualityChecked, ProcessMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processMonitorComparisonEvent",
        "event": "process monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a process monitor equality checked event"
    }
