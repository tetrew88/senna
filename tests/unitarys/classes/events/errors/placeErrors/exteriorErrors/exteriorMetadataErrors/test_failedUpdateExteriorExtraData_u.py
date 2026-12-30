"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExteriorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExteriorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExteriorExtraData
    target = ExteriorTarget()
    mothers = (FailedUpdatePlaceExtraData, ExteriorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "exteriorMetadataError",
        "event": "failed update exterior extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update exterior extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update exterior extra data error"
    }