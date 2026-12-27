"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.invalidSystemMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidSystemMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidSystemMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidSystemMonitorChecksum
    target = SystemMonitorTarget()
    mothers = (InvalidMonitorChecksum, SystemMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemMonitorAccessError",
        "event": "invalid system monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid system monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid system monitor checksum error"
    }
