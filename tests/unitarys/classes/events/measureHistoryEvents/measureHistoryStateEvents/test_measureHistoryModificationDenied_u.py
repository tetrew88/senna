"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryModificationDenied
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "measureHistoryStateEvent",
        "event": "measure history modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of measure history modification denied event",
        "classDescription": "class contained all basic information/functinality of a measure history modification denied event"
    }
