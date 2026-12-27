"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorComparisonEvents.systemMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_systemMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = SystemMonitorDiffChecked
    target = SystemMonitorTarget()
    mothers = (MonitorDiffChecked, SystemMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemMonitorComparisonEvent",
        "event": "system monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a system monitor diff checked event"
    }
