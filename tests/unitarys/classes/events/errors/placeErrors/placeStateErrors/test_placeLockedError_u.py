"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceLockedError
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeStateError",
        "event": "place locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of place locked error",
        "classDescription": "class contained all basic information/functinality of a place locked error"
    }