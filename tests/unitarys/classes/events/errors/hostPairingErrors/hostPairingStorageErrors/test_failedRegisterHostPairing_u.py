"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedRegisterHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "hostPairingStorageError",
        "event": "failed register host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed register host pairing error"
    }
