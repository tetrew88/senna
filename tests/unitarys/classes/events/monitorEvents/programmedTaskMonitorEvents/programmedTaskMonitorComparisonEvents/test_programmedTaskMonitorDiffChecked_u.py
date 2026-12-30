"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorComparisonEvents.programmedTaskMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ProgrammedTaskMonitorDiffChecked
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorDiffChecked, ProgrammedTaskMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskMonitorComparisonEvent",
        "event": "programmed task monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor diff checked event"
    }
