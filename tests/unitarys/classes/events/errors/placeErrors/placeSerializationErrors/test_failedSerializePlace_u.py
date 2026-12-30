"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeSerializationErrors.failedSerializePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializePlace
    target = PlaceTarget()
    mothers = (PlaceSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeSerializationError",
        "event": "failed serialize place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize place error",
        "classDescription": "class contained all basic information/functinality of a failed serialize place error"
    }