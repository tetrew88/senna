"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorAccessEvents.placeMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorInspected
    target = PlaceMonitorTarget()
    mothers = (MonitorInspected, PlaceMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "placeMonitorAccessEvent",
        "event": "place monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a place monitor inspected event"
    }