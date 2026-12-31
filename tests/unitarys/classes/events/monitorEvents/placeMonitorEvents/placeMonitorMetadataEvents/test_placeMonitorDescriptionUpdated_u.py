"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorDescriptionUpdated
    target = PlaceMonitorTarget()
    mothers = (MonitorDescriptionUpdated, PlaceMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "placeMonitorMetadataEvent",
        "event": "place monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a place monitor description updated event"
    }