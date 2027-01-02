"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.invalidTimerChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidTimerChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidTimerChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidTimerChecksum
    target = TimerTarget()
    mothers = (TimerAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "timerAccessError",
        "event": "invalid timer checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid timer checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid timer checksum error"
    }
