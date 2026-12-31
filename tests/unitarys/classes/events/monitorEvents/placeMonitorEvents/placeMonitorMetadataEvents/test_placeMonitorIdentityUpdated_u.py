"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorIdentityUpdated
    target = PlaceMonitorTarget()
    mothers = (MonitorIdentityUpdated, PlaceMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "placeMonitorMetadataEvent",
        "event": "place monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a place monitor identity updated event"
    }