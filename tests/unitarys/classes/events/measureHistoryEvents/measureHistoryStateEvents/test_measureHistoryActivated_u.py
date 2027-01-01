"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryActivated
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureHistoryStateEvent",
        "event": "measure history activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history activated event",
        "classDescription": "class contained all basic information/functinality of a measure history activated event"
    }
