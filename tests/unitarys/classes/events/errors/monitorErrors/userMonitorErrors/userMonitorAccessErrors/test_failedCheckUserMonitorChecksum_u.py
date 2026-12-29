"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.failedCheckUserMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckUserMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckUserMonitorChecksum
    target = UserMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, UserMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "userMonitorAccessError",
        "event": "failed check user monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check user monitor checksum error"
    }
