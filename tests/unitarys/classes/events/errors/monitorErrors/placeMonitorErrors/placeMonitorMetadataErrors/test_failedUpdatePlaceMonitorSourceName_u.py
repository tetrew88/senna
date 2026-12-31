"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.failedUpdatePlaceMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceMonitorSourceName
    target = PlaceMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, PlaceMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "placeMonitorMetadataError",
        "event": "failed update place monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update place monitor source name error"
    }