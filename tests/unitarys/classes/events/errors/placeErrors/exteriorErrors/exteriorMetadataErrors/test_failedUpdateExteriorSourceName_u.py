"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExteriorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExteriorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExteriorSourceName
    target = ExteriorTarget()
    mothers = (FailedUpdatePlaceSourceName, ExteriorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "exteriorMetadataError",
        "event": "failed update exterior source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update exterior source name error",
        "classDescription": "class contained all basic information/functinality of a failed update exterior source name error"
    }