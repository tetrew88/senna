"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryPriorityChanged
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "measureHistoryStateEvent",
        "event": "measure history priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history priority changed event",
        "classDescription": "class contained all basic information/functinality of a measure history priority changed event"
    }
