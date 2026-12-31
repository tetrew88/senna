"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorTimeToLiveUpdated
    target = PlaceMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, PlaceMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "placeMonitorLifeCycleEvent",
        "event": "place monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a place monitor time to live updated event"
    }