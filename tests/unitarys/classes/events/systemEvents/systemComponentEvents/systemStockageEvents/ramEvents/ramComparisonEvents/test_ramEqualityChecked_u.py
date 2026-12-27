"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_ramEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the RamEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = RamEqualityChecked
    target = RamTarget()
    mothers = (SystemStockageEqualityChecked, RamComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "ramComparisonEvent",
        "event": "ram equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram equality checked event",
        "classDescription": "class contained all basic information/functinality of a ram equality checked event"
    }
