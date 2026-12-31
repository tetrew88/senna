"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorExpired
    target = PlaceMonitorTarget()
    mothers = (MonitorExpired, PlaceMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleEvent",
        "event": "place monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor expired event",
        "classDescription": "class contained all basic information/functinality of a place monitor expired event"
    }