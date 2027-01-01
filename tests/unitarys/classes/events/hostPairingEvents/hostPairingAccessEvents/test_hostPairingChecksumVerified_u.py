"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingAccessEvents.hostPairingChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_hostPairingChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the HostPairingChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = HostPairingChecksumVerified
    target = HostPairingTarget()
    mothers = (HostPairingAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "hostPairingAccessEvent",
        "event": "host pairing checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing checksum verified event",
        "classDescription": "class contained all basic information/functinality of a host pairing checksum verified event"
    }
