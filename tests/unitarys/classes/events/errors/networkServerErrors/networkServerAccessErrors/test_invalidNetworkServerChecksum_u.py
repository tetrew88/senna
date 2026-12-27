"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.invalidNetworkServerChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidNetworkServerChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidNetworkServerChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidNetworkServerChecksum
    target = NetworkServerTarget()
    mothers = (NetworkServerAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "networkServerAccessError",
        "event": "invalid network server checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid network server checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid network server checksum error"
    }
