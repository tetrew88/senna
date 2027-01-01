"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryStateChanged
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "measureHistoryStateEvent",
        "event": "measure history state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history state changed event",
        "classDescription": "class contained all basic information/functinality of a measure history state changed event"
    }
