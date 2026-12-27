"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostSerializationErrors.sennaHostSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostSerializationError
    target = SennaHostTarget()
    mothers = (HostSerializationError, SennaHostError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaHostSerializationError",
        "event": "senna host serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna host serialization error",
        "classDescription": "class contained all basic information/functinality of all senna host serialization error of the core"
    }
