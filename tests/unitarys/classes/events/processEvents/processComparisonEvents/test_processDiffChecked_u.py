"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processComparisonEvents.processDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_processDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ProcessDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ProcessDiffChecked
    target = ProcessTarget()
    mothers = (ProcessComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processComparisonEvent",
        "event": "process diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process diff checked event",
        "classDescription": "class contained all basic information/functinality of a process diff checked event"
    }
