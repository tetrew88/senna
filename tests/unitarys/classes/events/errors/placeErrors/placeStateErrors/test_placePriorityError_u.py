"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlacePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlacePriorityError
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "placeStateError",
        "event": "place priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of place priority error",
        "classDescription": "class contained all basic information/functinality of a place priority error"
    }