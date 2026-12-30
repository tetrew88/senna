"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.failedChangePlaceFiles import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePlaceFiles_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePlaceFiles

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePlaceFiles
    target = PlaceTarget()
    mothers = (PlaceOperationError,)
    defaultValues = {
        "placeAction": "changeFiles",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationError",
        "event": "failed change place files",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change place files error",
        "classDescription": "class contained all basic information/functinality of a failed change place files error"
    }