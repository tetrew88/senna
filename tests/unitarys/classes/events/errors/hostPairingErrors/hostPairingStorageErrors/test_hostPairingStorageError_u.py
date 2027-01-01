"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.hostPairingStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingStorageError
    target = HostPairingTarget()
    mothers = (ClassStorageError, HostPairingError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "hostPairingStorageError",
        "event": "host pairing storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host pairing storage error",
        "classDescription": "class contained all basic information/functinality of all host pairing storage error of the core"
    }
