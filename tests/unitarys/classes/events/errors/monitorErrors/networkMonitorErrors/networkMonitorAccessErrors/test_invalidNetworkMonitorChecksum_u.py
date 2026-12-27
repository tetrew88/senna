"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.invalidNetworkMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidNetworkMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidNetworkMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidNetworkMonitorChecksum
    target = NetworkMonitorTarget()
    mothers = (InvalidMonitorChecksum, NetworkMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "networkMonitorAccessError",
        "event": "invalid network monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid network monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid network monitor checksum error"
    }
