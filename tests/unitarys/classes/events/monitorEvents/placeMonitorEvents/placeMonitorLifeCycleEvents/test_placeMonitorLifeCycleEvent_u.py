"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorLifeCycleEvent
    target = PlaceMonitorTarget()
    mothers = (MonitorLifeCycleEvent, PlaceMonitorEvent)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleEvent",
        "event": "place monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a place monitor life cycle event"
    }