"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.invalidMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidMonitorChecksum
    target = MonitorTarget()
    mothers = (MonitorAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "monitorAccessError",
        "event": "invalid monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid monitor checksum error"
    }
