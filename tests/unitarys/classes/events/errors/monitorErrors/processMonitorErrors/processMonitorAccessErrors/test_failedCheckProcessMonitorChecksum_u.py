"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.failedCheckProcessMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProcessMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProcessMonitorChecksum
    target = ProcessMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, ProcessMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "processMonitorAccessError",
        "event": "failed check process monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check process monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check process monitor checksum error"
    }
