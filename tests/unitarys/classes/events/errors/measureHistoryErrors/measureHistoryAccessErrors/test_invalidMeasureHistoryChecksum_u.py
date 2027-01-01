"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.invalidMeasureHistoryChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidMeasureHistoryChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidMeasureHistoryChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidMeasureHistoryChecksum
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "measureHistoryAccessError",
        "event": "invalid measure history checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid measure history checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid measure history checksum error"
    }
