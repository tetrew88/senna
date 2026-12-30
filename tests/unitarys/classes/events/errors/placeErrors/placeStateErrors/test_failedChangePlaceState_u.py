"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedChangePlaceState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePlaceState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePlaceState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePlaceState
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "placeStateError",
        "event": "failed change place state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change place state error",
        "classDescription": "class contained all basic information/functinality of a failed change place state error"
    }