"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.placeOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceOperationError
    target = PlaceTarget()
    mothers = (PlaceOperationEvent, PlaceError)
    defaultValues = {
        "placeAction": "",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationError",
        "event": "place operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place operation error",
        "classDescription": "class contained all basic information/functinality of all place operation error of the core"
    }