"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceStateError
    target = PlaceTarget()
    mothers = (ClassStateError, PlaceError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "placeStateError",
        "event": "place state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place state error",
        "classDescription": "class contained all basic information/functinality of all place state error of the core"
    }