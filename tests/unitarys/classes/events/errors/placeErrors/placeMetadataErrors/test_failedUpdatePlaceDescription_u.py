"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceDescription
    target = PlaceTarget()
    mothers = (PlaceMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "placeMetadataError",
        "event": "failed update place description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place description error",
        "classDescription": "class contained all basic information/functinality of a failed update place description error"
    }