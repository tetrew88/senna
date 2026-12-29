"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.failedCheckEventMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEventMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEventMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEventMonitorChecksum
    target = EventMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, EventMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "eventMonitorAccessError",
        "event": "failed check event monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check event monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check event monitor checksum error"
    }
