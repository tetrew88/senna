"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostSerializationErrors.failedDeserializeSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeSennaHost
    target = SennaHostTarget()
    mothers = (FailedDeserializeHost, SennaHostSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaHostSerializationError",
        "event": "failed deserialize senna host",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize senna host error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize senna host error"
    }
