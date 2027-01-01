"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingSerializationErrors.hostPairingSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingSerializationError
    target = HostPairingTarget()
    mothers = (ClassSerializationError, HostPairingError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostPairingSerializationError",
        "event": "host pairing serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host pairing serialization error",
        "classDescription": "class contained all basic information/functinality of all host pairing serialization error of the core"
    }
