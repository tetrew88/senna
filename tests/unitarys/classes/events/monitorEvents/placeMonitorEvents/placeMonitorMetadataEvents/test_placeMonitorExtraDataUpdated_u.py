"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorExtraDataUpdated
    target = PlaceMonitorTarget()
    mothers = (MonitorExtraDataUpdated, PlaceMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "placeMonitorMetadataEvent",
        "event": "place monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a place monitor extra data updated event"
    }