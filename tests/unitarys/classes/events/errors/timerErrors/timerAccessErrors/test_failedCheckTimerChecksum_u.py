"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.failedCheckTimerChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckTimerChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckTimerChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckTimerChecksum
    target = TimerTarget()
    mothers = (TimerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "timerAccessError",
        "event": "failed check timer checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check timer checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check timer checksum error"
    }
