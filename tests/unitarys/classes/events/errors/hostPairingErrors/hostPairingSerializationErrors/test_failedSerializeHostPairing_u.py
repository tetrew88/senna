"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingSerializationErrors.failedSerializeHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostPairingSerializationError",
        "event": "failed serialize host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed serialize host pairing error"
    }
