"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceSerializationErrors.protocolDeviceSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceSerializationError
    target = ProtocolDeviceTarget()
    mothers = (ClassSerializationError, ProtocolDeviceError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolDeviceSerializationError",
        "event": "protocol device serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol device serialization error",
        "classDescription": "class contained all basic information/functinality of all protocol device serialization error of the core"
    }