"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.invalidProtocolChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidProtocolChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidProtocolChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidProtocolChecksum
    target = ProtocolTarget()
    mothers = (ProtocolAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "protocolAccessError",
        "event": "invalid protocol checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid protocol checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid protocol checksum error"
    }