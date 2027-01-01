"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryAccessEvents.measureHistoryInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryInspected
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "measureHistoryAccessEvent",
        "event": "measure history inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history inspected event",
        "classDescription": "class contained all basic information/functinality of a measure history inspected event"
    }
