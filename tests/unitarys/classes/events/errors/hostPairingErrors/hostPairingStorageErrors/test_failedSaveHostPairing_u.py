"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedSaveHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "hostPairingStorageError",
        "event": "failed save host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed save host pairing error"
    }
