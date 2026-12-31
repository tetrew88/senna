"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.failedCheckProtocolChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProtocolChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocolChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProtocolChecksum
    target = ProtocolTarget()
    mothers = (ProtocolAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "protocolAccessError",
        "event": "failed check protocol checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocol checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check protocol checksum error"
    }