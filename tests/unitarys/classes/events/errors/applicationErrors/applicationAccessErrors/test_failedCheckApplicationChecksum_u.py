"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.failedCheckApplicationChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckApplicationChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckApplicationChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckApplicationChecksum
    target = ApplicationTarget()
    mothers = (ApplicationAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "applicationAccessError",
        "event": "failed check application checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check application checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check application checksum error"
    }
