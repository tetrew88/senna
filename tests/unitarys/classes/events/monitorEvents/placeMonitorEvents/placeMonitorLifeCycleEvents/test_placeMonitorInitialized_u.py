"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorInitialized
    target = PlaceMonitorTarget()
    mothers = (MonitorInitialized, PlaceMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleEvent",
        "event": "place monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a place monitor initialized event"
    }