"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskComparisonEvents.programmedTaskEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ProgrammedTaskEqualityChecked
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskComparisonEvent",
        "event": "programmed task equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task equality checked event",
        "classDescription": "class contained all basic information/functinality of a programmed task equality checked event"
    }
