"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.failedCheckChildModeChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckChildModeChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckChildModeChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckChildModeChecksum
    target = ChildModeTarget()
    mothers = (ChildModeAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "childModeAccessError",
        "event": "failed check child mode checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check child mode checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check child mode checksum error"
    }
