"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryOperationEvents.measureHistoryCleaned import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryCleaned_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryCleaned

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryCleaned
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryOperationEvent,)
    defaultValues = {
        "measureHistoryOperation": "clean",
        "eventType": "measureHistoryOperationEvent",
        "event": "measure history cleaned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history cleaned event",
        "classDescription": "class contained all basic information/functinality of a measure history cleaned event"
    }
