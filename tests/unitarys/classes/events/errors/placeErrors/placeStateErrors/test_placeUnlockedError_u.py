"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceUnlockedError
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeStateError",
        "event": "place unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of place unlocked error",
        "classDescription": "class contained all basic information/functinality of a place unlocked error"
    }