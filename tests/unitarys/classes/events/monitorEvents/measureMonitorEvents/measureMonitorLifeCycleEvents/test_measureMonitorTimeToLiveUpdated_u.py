"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorTimeToLiveUpdated
    target = MeasureMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, MeasureMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "measureMonitorLifeCycleEvent",
        "event": "measure monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a measure monitor time to live updated event"
    }