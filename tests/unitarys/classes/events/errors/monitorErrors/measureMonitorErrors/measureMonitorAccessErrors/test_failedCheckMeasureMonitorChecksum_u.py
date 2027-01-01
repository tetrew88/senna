"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.failedCheckMeasureMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckMeasureMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMeasureMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckMeasureMonitorChecksum
    target = MeasureMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, MeasureMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "measureMonitorAccessError",
        "event": "failed check measure monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check measure monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check measure monitor checksum error"
    }