"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.invalidProtocolDeviceChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidProtocolDeviceChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidProtocolDeviceChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidProtocolDeviceChecksum
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "protocolDeviceAccessError",
        "event": "invalid protocol device checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid protocol device checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid protocol device checksum error"
    }