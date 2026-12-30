"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceSourceName
    target = PlaceTarget()
    mothers = (PlaceMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "placeMetadataError",
        "event": "failed update place source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place source name error",
        "classDescription": "class contained all basic information/functinality of a failed update place source name error"
    }