"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.invalidProcessMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidProcessMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidProcessMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidProcessMonitorChecksum
    target = ProcessMonitorTarget()
    mothers = (InvalidMonitorChecksum, ProcessMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "processMonitorAccessError",
        "event": "invalid process monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid process monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid process monitor checksum error"
    }
