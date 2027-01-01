"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryTimeToLiveUpdated
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "measureHistoryLifeCycleEvent",
        "event": "measure history time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history time to live updated event",
        "classDescription": "class contained all basic information/functinality of a measure history time to live updated event"
    }
