"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.failedUpdatePlaceMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceMonitorExtraData
    target = PlaceMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, PlaceMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "placeMonitorMetadataError",
        "event": "failed update place monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update place monitor extra data error"
    }