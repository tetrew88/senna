"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExteriorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExteriorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExteriorDescription
    target = ExteriorTarget()
    mothers = (FailedUpdatePlaceDescription, ExteriorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "exteriorMetadataError",
        "event": "failed update exterior description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update exterior description error",
        "classDescription": "class contained all basic information/functinality of a failed update exterior description error"
    }