"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.failedAddExteriorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddExteriorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddExteriorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddExteriorTag
    target = ExteriorTarget()
    mothers = (FailedAddPlaceTag, ExteriorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "exteriorTagsError",
        "event": "failed add exterior tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add exterior tag error",
        "classDescription": "class contained all basic information/functinality of a failed add exterior tag error"
    }