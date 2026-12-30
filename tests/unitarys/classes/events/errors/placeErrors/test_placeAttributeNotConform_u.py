"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceAttributeNotConform
    target = PlaceTarget()
    mothers = (ClassAttributeNotConform, PlaceError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "placeError",
        "event": "place attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of place attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a place attribute not conform error"
    }