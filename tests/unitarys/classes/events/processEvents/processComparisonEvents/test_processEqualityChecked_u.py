"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processComparisonEvents.processEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_processEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ProcessEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ProcessEqualityChecked
    target = ProcessTarget()
    mothers = (ProcessComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processComparisonEvent",
        "event": "process equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process equality checked event",
        "classDescription": "class contained all basic information/functinality of a process equality checked event"
    }
