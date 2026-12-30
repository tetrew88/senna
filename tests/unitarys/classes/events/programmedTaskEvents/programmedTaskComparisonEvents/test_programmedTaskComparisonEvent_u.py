"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskComparisonEvents.programmedTaskComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProgrammedTaskComparisonEvent
    target = ProgrammedTaskTarget()
    mothers = (ClassComparisonEvent, ProgrammedTaskEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskComparisonEvent",
        "event": "programmed task comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task comparison event",
        "classDescription": "class contained all basic information/functinality of a programmed task comparison event"
    }
