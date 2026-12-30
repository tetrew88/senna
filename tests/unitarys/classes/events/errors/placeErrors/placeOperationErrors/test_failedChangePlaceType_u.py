"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.failedChangePlaceType import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePlaceType_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePlaceType

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePlaceType
    target = PlaceTarget()
    mothers = (PlaceOperationError,)
    defaultValues = {
        "placeAction": "changeType",
        "placeAttributeName": "placeType",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationError",
        "event": "failed change place type",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change place type error",
        "classDescription": "class contained all basic information/functinality of a failed change place type error"
    }