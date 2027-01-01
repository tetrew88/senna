"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.invalidMeasureMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidMeasureMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidMeasureMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidMeasureMonitorChecksum
    target = MeasureMonitorTarget()
    mothers = (InvalidMonitorChecksum, MeasureMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "measureMonitorAccessError",
        "event": "invalid measure monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid measure monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid measure monitor checksum error"
    }