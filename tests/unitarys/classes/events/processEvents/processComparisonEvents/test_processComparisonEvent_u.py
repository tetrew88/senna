"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processComparisonEvents.processComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_processComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProcessComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProcessComparisonEvent
    target = ProcessTarget()
    mothers = (ClassComparisonEvent, ProcessEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processComparisonEvent",
        "event": "process comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process comparison event",
        "classDescription": "class contained all basic information/functinality of a process comparison event"
    }
