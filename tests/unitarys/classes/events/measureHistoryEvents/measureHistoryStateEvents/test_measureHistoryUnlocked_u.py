"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryUnlocked
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureHistoryStateEvent",
        "event": "measure history unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history unlocked event",
        "classDescription": "class contained all basic information/functinality of a measure history unlocked event"
    }
