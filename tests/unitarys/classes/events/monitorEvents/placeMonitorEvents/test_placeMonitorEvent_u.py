"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorEvent
    target = PlaceMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "placeMonitorEvent",
        "event": "place monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor event",
        "classDescription": "class contained all basic information/functinality of all place monitor event of the core"
    }