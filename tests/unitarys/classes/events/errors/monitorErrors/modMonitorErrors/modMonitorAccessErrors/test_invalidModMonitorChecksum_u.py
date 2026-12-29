"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.invalidModMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidModMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidModMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidModMonitorChecksum
    target = ModMonitorTarget()
    mothers = (InvalidMonitorChecksum, ModMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "modMonitorAccessError",
        "event": "invalid mod monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid mod monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid mod monitor checksum error"
    }
