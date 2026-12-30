"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.failedRemovePlaceTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemovePlaceTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemovePlaceTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemovePlaceTag
    target = PlaceTarget()
    mothers = (PlaceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "placeTagsError",
        "event": "failed remove place tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove place tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove place tag error"
    }