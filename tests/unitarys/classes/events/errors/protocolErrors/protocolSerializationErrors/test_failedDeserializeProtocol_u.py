"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolSerializationErrors.failedDeserializeProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeProtocol
    target = ProtocolTarget()
    mothers = (ProtocolSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolSerializationError",
        "event": "failed deserialize protocol",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize protocol error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize protocol error"
    }