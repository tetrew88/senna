"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryOperationEvents.measureHistoryOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryOperationEvent
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryEvent,)
    defaultValues = {
        "measureHistoryOperation": "",
        "eventType": "measureHistoryOperationEvent",
        "event": "measure history operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history operation event",
        "classDescription": "class contained all basic information/functinality of all measure history operation event of the core"
    }
