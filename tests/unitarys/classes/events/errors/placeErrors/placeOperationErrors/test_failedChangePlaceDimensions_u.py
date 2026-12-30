"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.failedChangePlaceDimensions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePlaceDimensions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePlaceDimensions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePlaceDimensions
    target = PlaceTarget()
    mothers = (PlaceOperationError,)
    defaultValues = {
        "placeAction": "changeDimensions",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationError",
        "event": "failed change place dimensions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change place dimensions error",
        "classDescription": "class contained all basic information/functinality of a failed change place dimensions error"
    }