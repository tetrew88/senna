"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryConformityChecked
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureHistoryStateEvent",
        "event": "measure history conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history conformity checked event",
        "classDescription": "class contained all basic information/functinality of a measure history conformity checked event"
    }
