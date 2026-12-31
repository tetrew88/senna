"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorSourceNameUpdated
    target = PlaceMonitorTarget()
    mothers = (MonitorSourceNameUpdated, PlaceMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "placeMonitorMetadataEvent",
        "event": "place monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a place monitor source name updated event"
    }