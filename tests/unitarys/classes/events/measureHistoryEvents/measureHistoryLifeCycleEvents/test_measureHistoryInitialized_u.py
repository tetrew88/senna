"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryInitialized
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleEvent,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleEvent",
        "event": "measure history initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history initialized event",
        "classDescription": "class contained all basic information/functinality of a measure history initialized event"
    }
