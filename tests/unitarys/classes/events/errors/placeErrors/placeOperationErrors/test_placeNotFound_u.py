"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.placeNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceNotFound
    target = PlaceTarget()
    mothers = (PlaceOperationError,)
    defaultValues = {
        "placeAction": "search",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationError",
        "event": "place not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of place not found error",
        "classDescription": "class contained all basic information/functinality of a place not found error"
    }