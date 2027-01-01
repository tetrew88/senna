"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryLocked
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureHistoryStateEvent",
        "event": "measure history locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history locked event",
        "classDescription": "class contained all basic information/functinality of a measure history locked event"
    }
