"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryComparisonEvents.measureHistoryComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_measureHistoryComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = MeasureHistoryComparisonEvent
    target = MeasureHistoryTarget()
    mothers = (ClassComparisonEvent, MeasureHistoryEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureHistoryComparisonEvent",
        "event": "measure history comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history comparison event",
        "classDescription": "class contained all basic information/functinality of a measure history comparison event"
    }
