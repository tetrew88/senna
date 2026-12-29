"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.invalidUserMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidUserMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidUserMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidUserMonitorChecksum
    target = UserMonitorTarget()
    mothers = (InvalidMonitorChecksum, UserMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "userMonitorAccessError",
        "event": "invalid user monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid user monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid user monitor checksum error"
    }
