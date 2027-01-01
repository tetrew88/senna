"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryDisabled
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureHistoryStateEvent",
        "event": "measure history disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history disabled event",
        "classDescription": "class contained all basic information/functinality of a measure history disabled event"
    }
