"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.failedCheckSystemMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSystemMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSystemMonitorChecksum
    target = SystemMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, SystemMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemMonitorAccessError",
        "event": "failed check system monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check system monitor checksum error"
    }
