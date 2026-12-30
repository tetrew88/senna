"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceExtraData
    target = PlaceTarget()
    mothers = (PlaceMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "placeMetadataError",
        "event": "failed update place extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update place extra data error"
    }