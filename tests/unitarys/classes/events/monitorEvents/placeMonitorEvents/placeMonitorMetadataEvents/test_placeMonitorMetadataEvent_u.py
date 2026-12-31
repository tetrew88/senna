"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorMetadataEvent
    target = PlaceMonitorTarget()
    mothers = (MonitorMetadataEvent, PlaceMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "placeMonitorMetadataEvent",
        "event": "place monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a place monitor metadata event"
    }