"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorTimeToLiveResetted
    target = PlaceMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, PlaceMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "placeMonitorLifeCycleEvent",
        "event": "place monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a place monitor time to live resetted event"
    }