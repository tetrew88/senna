"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExteriorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExteriorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExteriorIdentity
    target = ExteriorTarget()
    mothers = (FailedUpdatePlaceIdentity, ExteriorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "exteriorMetadataError",
        "event": "failed update exterior identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update exterior identity error",
        "classDescription": "class contained all basic information/functinality of a failed update exterior identity error"
    }