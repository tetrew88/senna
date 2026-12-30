"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerComparisonEvents.programmedTaskManagerDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskManagerDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ProgrammedTaskManagerDiffChecked
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskManagerComparisonEvent",
        "event": "programmed task manager diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager diff checked event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager diff checked event"
    }
