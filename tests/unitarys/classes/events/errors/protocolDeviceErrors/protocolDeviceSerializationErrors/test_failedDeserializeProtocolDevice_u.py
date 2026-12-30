"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceSerializationErrors.failedDeserializeProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolDeviceSerializationError",
        "event": "failed deserialize protocol device",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize protocol device error"
    }