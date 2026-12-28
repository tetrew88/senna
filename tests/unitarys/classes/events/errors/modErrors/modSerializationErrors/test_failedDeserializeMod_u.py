"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modSerializationErrors.failedDeserializeMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeMod
    target = ModTarget()
    mothers = (ModSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modSerializationError",
        "event": "failed deserialize mod",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize mod error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize mod error"
    }
