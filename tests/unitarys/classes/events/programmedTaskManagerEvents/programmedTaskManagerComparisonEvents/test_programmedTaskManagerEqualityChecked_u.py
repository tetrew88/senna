"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerComparisonEvents.programmedTaskManagerEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskManagerEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ProgrammedTaskManagerEqualityChecked
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskManagerComparisonEvent",
        "event": "programmed task manager equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager equality checked event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager equality checked event"
    }
