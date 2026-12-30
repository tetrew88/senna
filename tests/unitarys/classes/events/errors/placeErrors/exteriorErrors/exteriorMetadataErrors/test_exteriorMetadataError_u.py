"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.exteriorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorMetadataError
    target = ExteriorTarget()
    mothers = (PlaceMetadataError, ExteriorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "exteriorMetadataError",
        "event": "exterior metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of exterior metadata error",
        "classDescription": "class contained all basic information/functinality of all exterior metadata error of the core"
    }