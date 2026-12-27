"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.failedCheckEventChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEventChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEventChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEventChecksum
    target = EventTarget()
    mothers = (EventAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "eventAccessError",
        "event": "failed check event checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check event checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check event checksum error"
    }
