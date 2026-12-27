"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.failedCheckHostChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHostChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHostChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHostChecksum
    target = HostTarget()
    mothers = (HostAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "hostAccessError",
        "event": "failed check host checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check host checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check host checksum error"
    }
