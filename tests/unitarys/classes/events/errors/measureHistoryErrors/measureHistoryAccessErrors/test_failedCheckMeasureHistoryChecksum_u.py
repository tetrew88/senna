"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.failedCheckMeasureHistoryChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckMeasureHistoryChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMeasureHistoryChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckMeasureHistoryChecksum
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "measureHistoryAccessError",
        "event": "failed check measure history checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check measure history checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check measure history checksum error"
    }
