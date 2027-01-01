"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryTimeToLiveResetted
    target = MeasureHistoryTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MeasureHistoryTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "measureHistoryLifeCycleEvent",
        "event": "measure history time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a measure history time to live resetted event"
    }
