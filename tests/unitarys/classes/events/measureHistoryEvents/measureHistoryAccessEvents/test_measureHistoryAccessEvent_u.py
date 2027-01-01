"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryAccessEvents.measureHistoryAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryAccessEvent
    target = MeasureHistoryTarget()
    mothers = (ClassAccessEvent, MeasureHistoryEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "measureHistoryAccessEvent",
        "event": "measure history access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history access event",
        "classDescription": "class contained all basic information/functinality of a measure history access event"
    }
