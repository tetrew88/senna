"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceNotConform
    target = PlaceTarget()
    mothers = (ClassNotConform, PlaceError)
    defaultValues = {
        "eventType": "placeError",
        "event": "place not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of place not conform error",
        "classDescription": "class contained all basic information/functinality of a place not conform error"
    }