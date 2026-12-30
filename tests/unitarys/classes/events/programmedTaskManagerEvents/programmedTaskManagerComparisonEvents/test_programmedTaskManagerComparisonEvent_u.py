"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerComparisonEvents.programmedTaskManagerComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskManagerComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProgrammedTaskManagerComparisonEvent
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassComparisonEvent, ProgrammedTaskManagerEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskManagerComparisonEvent",
        "event": "programmed task manager comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager comparison event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager comparison event"
    }
