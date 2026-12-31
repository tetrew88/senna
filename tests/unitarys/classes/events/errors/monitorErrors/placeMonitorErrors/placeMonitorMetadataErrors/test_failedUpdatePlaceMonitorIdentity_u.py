"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.failedUpdatePlaceMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceMonitorIdentity
    target = PlaceMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, PlaceMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "placeMonitorMetadataError",
        "event": "failed update place monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update place monitor identity error"
    }