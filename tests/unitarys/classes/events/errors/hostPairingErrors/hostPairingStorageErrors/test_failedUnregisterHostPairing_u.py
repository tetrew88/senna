"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedUnregisterHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "hostPairingStorageError",
        "event": "failed unregister host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed unregister host pairing error"
    }
