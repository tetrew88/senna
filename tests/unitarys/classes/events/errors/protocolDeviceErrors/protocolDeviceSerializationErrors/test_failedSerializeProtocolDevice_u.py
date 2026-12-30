"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceSerializationErrors.failedSerializeProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolDeviceSerializationError",
        "event": "failed serialize protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed serialize protocol device error"
    }