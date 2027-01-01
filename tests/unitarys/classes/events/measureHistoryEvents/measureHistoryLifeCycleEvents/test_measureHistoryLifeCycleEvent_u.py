"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryLifeCycleEvent
    target = MeasureHistoryTarget()
    mothers = (ClassLifeCycleEvent, MeasureHistoryEvent)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleEvent",
        "event": "measure history life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history life cycle event",
        "classDescription": "class contained all basic information/functinality of a measure history life cycle event"
    }
