"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryComparisonEvents.measureHistoryEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_measureHistoryEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = MeasureHistoryEqualityChecked
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureHistoryComparisonEvent",
        "event": "measure history equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history equality checked event",
        "classDescription": "class contained all basic information/functinality of a measure history equality checked event"
    }
