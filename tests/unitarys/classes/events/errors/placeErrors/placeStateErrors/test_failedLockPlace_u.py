"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedLockPlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockPlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockPlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockPlace
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeStateError",
        "event": "failed lock place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock place error",
        "classDescription": "class contained all basic information/functinality of a failed lock place error"
    }