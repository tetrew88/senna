"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorTimeToLiveResetted
    target = MeasureMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, MeasureMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "measureMonitorLifeCycleEvent",
        "event": "measure monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a measure monitor time to live resetted event"
    }