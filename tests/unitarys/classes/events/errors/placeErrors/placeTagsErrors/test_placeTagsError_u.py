"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.placeTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceTagsError
    target = PlaceTarget()
    mothers = (ClassTagsError, PlaceError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "placeTagsError",
        "event": "place tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place tags error",
        "classDescription": "class contained all basic information/functinality of all place tags error of the core"
    }