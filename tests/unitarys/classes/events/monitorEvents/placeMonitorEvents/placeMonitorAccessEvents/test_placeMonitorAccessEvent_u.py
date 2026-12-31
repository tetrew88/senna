"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorAccessEvents.placeMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorAccessEvent
    target = PlaceMonitorTarget()
    mothers = (MonitorAccessEvent, PlaceMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "placeMonitorAccessEvent",
        "event": "place monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor access event",
        "classDescription": "class contained all basic information/functinality of a place monitor access event"
    }