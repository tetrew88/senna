"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorComparisonEvents.programmedTaskMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ProgrammedTaskMonitorEqualityChecked
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorEqualityChecked, ProgrammedTaskMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskMonitorComparisonEvent",
        "event": "programmed task monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor equality checked event"
    }
