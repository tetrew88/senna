"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryEvent
    target = MeasureHistoryTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "measureHistoryEvent",
        "event": "measure history event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history event",
        "classDescription": "class contained all basic information/functinality of all measure history event of the core"
    }
