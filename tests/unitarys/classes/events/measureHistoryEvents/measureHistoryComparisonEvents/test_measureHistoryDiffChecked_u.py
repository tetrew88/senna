"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryComparisonEvents.measureHistoryDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_measureHistoryDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = MeasureHistoryDiffChecked
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryComparisonEvent,)
    hiddenAttributes = ("measureHistoryActions",)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureHistoryComparisonEvent",
        "event": "measure history diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history diff checked event",
        "classDescription": "class contained all basic information/functinality of a measure history diff checked event"
    }
