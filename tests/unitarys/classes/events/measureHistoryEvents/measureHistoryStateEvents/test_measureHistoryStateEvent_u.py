"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryStateEvent
    target = MeasureHistoryTarget()
    mothers = (ClassStateEvent, MeasureHistoryEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "measureHistoryStateEvent",
        "event": "measure history state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history state event",
        "classDescription": "class contained all basic information/functinality of a measure history state event"
    }
