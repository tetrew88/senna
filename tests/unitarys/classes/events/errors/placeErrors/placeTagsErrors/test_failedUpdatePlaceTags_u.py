"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.failedUpdatePlaceTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceTags
    target = PlaceTarget()
    mothers = (PlaceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "placeTagsError",
        "event": "failed update place tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place tags error",
        "classDescription": "class contained all basic information/functinality of a failed update place tags error"
    }