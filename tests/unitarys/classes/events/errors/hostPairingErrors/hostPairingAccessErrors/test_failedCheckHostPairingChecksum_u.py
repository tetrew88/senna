"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.failedCheckHostPairingChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHostPairingChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHostPairingChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHostPairingChecksum
    target = HostPairingTarget()
    mothers = (HostPairingAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "hostPairingAccessError",
        "event": "failed check host pairing checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check host pairing checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check host pairing checksum error"
    }
