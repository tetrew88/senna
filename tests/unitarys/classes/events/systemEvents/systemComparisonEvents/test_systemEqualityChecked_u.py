"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_systemEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the SystemEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = SystemEqualityChecked
    target = SystemTarget()
    mothers = (SystemComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComparisonEvent",
        "event": "system equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system equality checked event",
        "classDescription": "class contained all basic information/functinality of a system equality checked event"
    }
