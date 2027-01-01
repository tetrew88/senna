"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingSerializationErrors.failedDeserializeHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostPairingSerializationError",
        "event": "failed deserialize host pairing",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize host pairing error"
    }
