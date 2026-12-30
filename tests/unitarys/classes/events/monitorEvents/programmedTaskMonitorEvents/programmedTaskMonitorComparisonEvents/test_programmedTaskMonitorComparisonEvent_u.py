"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorComparisonEvents.programmedTaskMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProgrammedTaskMonitorComparisonEvent
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorComparisonEvent, ProgrammedTaskMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskMonitorComparisonEvent",
        "event": "programmed task monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor comparison event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor comparison event"
    }
