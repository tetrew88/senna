"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorComparisonEvents.processMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_processMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProcessMonitorComparisonEvent
    target = ProcessMonitorTarget()
    mothers = (MonitorComparisonEvent, ProcessMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processMonitorComparisonEvent",
        "event": "process monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor comparison event",
        "classDescription": "class contained all basic information/functinality of a process monitor comparison event"
    }
