"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeSerializationErrors.failedDeserializePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializePlace
    target = PlaceTarget()
    mothers = (PlaceSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeSerializationError",
        "event": "failed deserialize place",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize place error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize place error"
    }