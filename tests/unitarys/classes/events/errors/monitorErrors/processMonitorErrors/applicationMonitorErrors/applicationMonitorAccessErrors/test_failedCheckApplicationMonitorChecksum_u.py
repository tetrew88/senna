"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.failedCheckApplicationMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckApplicationMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckApplicationMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckApplicationMonitorChecksum
    target = ApplicationMonitorTarget()
    mothers = (FailedCheckProcessMonitorChecksum, ApplicationMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "applicationMonitorAccessError",
        "event": "failed check application monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check application monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check application monitor checksum error"
    }
