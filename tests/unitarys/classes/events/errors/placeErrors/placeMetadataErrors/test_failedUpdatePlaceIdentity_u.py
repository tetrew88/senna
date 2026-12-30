"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceIdentity
    target = PlaceTarget()
    mothers = (PlaceMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "placeMetadataError",
        "event": "failed update place identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place identity error",
        "classDescription": "class contained all basic information/functinality of a failed update place identity error"
    }