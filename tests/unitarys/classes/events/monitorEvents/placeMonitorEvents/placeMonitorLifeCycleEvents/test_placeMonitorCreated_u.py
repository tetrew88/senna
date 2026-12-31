"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorCreated
    target = PlaceMonitorTarget()
    mothers = (MonitorCreated, PlaceMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleEvent",
        "event": "place monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor created event",
        "classDescription": "class contained all basic information/functinality of a place monitor created event"
    }