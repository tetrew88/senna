"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceInactiveError
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeStateError",
        "event": "place inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of place inactive error",
        "classDescription": "class contained all basic information/functinality of a place inactive error"
    }