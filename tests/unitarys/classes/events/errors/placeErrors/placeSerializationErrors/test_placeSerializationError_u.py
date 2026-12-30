"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeSerializationErrors.placeSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceSerializationError
    target = PlaceTarget()
    mothers = (ClassSerializationError, PlaceError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeSerializationError",
        "event": "place serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place serialization error",
        "classDescription": "class contained all basic information/functinality of all place serialization error of the core"
    }