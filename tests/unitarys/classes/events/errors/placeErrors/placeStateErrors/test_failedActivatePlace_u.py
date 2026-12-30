"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedActivatePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivatePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivatePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivatePlace
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeStateError",
        "event": "failed activate place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate place error",
        "classDescription": "class contained all basic information/functinality of a failed activate place error"
    }