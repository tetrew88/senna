"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceActiveError
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeStateError",
        "event": "place active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of place active error",
        "classDescription": "class contained all basic information/functinality of a place active error"
    }