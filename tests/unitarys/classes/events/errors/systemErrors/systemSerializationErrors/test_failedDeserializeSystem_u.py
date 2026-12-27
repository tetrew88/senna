"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.failedDeserializeSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeSystem
    target = SystemTarget()
    mothers = (SystemSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemSerializationError",
        "event": "failed deserialize system",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize system error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize system error"
    }
