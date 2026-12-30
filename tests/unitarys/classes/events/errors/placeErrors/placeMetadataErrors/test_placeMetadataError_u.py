"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.placeMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMetadataError
    target = PlaceTarget()
    mothers = (ClassMetadataError, PlaceError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "placeMetadataError",
        "event": "place metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place metadata error",
        "classDescription": "class contained all basic information/functinality of all place metadata error of the core"
    }