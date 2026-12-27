"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.invalidNetworkClientChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidNetworkClientChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidNetworkClientChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidNetworkClientChecksum
    target = NetworkClientTarget()
    mothers = (NetworkClientAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "networkClientAccessError",
        "event": "invalid network client checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid network client checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid network client checksum error"
    }
