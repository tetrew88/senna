"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busSerializationErrors.failedDeserializeBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeBus
    target = BusTarget()
    mothers = (BusSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "busSerializationError",
        "event": "failed deserialize bus",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize bus error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize bus error"
    }
