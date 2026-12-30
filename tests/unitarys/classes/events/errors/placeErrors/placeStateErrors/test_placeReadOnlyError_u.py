"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceReadOnlyError
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeStateError",
        "event": "place read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of place read only error",
        "classDescription": "class contained all basic information/functinality of a place read only error"
    }