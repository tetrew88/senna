"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.failedUpdatePlaceMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceMonitorDescription
    target = PlaceMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, PlaceMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "placeMonitorMetadataError",
        "event": "failed update place monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update place monitor description error"
    }