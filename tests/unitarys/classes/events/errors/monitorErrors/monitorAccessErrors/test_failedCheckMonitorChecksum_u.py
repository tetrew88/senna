"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.failedCheckMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckMonitorChecksum
    target = MonitorTarget()
    mothers = (MonitorAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "monitorAccessError",
        "event": "failed check monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check monitor checksum error"
    }
