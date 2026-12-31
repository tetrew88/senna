"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.placeMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorMetadataError
    target = PlaceMonitorTarget()
    mothers = (MonitorMetadataError, PlaceMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "placeMonitorMetadataError",
        "event": "place monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a place monitor metadata error"
    }