"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedChangePlacePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePlacePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePlacePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePlacePriority
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "placeStateError",
        "event": "failed change place priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change place priority error",
        "classDescription": "class contained all basic information/functinality of a failed change place priority error"
    }