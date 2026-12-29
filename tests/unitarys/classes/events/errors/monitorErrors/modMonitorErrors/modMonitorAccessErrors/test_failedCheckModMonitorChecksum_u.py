"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.failedCheckModMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckModMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckModMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckModMonitorChecksum
    target = ModMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, ModMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "modMonitorAccessError",
        "event": "failed check mod monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check mod monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check mod monitor checksum error"
    }
