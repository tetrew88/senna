"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.invalidEventMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidEventMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidEventMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidEventMonitorChecksum
    target = EventMonitorTarget()
    mothers = (InvalidMonitorChecksum, EventMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "eventMonitorAccessError",
        "event": "invalid event monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid event monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid event monitor checksum error"
    }
