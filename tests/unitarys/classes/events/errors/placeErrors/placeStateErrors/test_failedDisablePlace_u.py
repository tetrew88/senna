"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedDisablePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisablePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisablePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisablePlace
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeStateError",
        "event": "failed disable place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable place error",
        "classDescription": "class contained all basic information/functinality of a failed disable place error"
    }