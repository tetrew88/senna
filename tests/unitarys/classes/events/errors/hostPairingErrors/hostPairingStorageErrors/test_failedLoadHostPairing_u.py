"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedLoadHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "hostPairingStorageError",
        "event": "failed load host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed load host pairing error"
    }
