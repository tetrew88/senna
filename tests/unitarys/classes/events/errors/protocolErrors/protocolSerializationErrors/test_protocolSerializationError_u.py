"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolSerializationErrors.protocolSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolSerializationError
    target = ProtocolTarget()
    mothers = (ClassSerializationError, ProtocolError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolSerializationError",
        "event": "protocol serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol serialization error",
        "classDescription": "class contained all basic information/functinality of all protocol serialization error of the core"
    }