"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskComparisonEvents.programmedTaskDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ProgrammedTaskDiffChecked
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskComparisonEvent,)
    hiddenAttributes = ("programmedTaskActionParameters",)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskComparisonEvent",
        "event": "programmed task diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task diff checked event",
        "classDescription": "class contained all basic information/functinality of a programmed task diff checked event"
    }
