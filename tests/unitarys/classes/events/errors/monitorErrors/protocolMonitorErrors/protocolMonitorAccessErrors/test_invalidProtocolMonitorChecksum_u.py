"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.invalidProtocolMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidProtocolMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidProtocolMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidProtocolMonitorChecksum
    target = ProtocolMonitorTarget()
    mothers = (InvalidMonitorChecksum, ProtocolMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "protocolMonitorAccessError",
        "event": "invalid protocol monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid protocol monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid protocol monitor checksum error"
    }
