"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.invalidHostPairingChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidHostPairingChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidHostPairingChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidHostPairingChecksum
    target = HostPairingTarget()
    mothers = (HostPairingAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "hostPairingAccessError",
        "event": "invalid host pairing checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid host pairing checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid host pairing checksum error"
    }
