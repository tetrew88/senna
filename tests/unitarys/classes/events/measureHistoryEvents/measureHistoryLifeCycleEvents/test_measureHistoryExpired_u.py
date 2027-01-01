"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryExpired
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleEvent,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleEvent",
        "event": "measure history expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history expired event",
        "classDescription": "class contained all basic information/functinality of a measure history expired event"
    }
