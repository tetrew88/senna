"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolSerializationErrors.failedSerializeProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeProtocol
    target = ProtocolTarget()
    mothers = (ProtocolSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolSerializationError",
        "event": "failed serialize protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize protocol error",
        "classDescription": "class contained all basic information/functinality of a failed serialize protocol error"
    }