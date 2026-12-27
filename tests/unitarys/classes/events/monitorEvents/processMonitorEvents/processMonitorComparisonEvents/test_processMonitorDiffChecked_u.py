"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorComparisonEvents.processMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_processMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ProcessMonitorDiffChecked
    target = ProcessMonitorTarget()
    mothers = (MonitorDiffChecked, ProcessMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processMonitorComparisonEvent",
        "event": "process monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a process monitor diff checked event"
    }
