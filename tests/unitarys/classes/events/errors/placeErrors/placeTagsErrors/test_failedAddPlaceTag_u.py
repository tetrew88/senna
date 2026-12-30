"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.failedAddPlaceTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddPlaceTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddPlaceTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddPlaceTag
    target = PlaceTarget()
    mothers = (PlaceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "placeTagsError",
        "event": "failed add place tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add place tag error",
        "classDescription": "class contained all basic information/functinality of a failed add place tag error"
    }