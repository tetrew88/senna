"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessSerializationErrors.failedDeserializeSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedDeserializeProcess, SennaProcessSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaProcessSerializationError",
        "event": "failed deserialize senna process",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize senna process error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize senna process error"
    }
