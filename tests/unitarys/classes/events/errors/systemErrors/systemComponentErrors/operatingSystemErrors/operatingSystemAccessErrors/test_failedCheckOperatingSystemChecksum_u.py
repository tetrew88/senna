"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedCheckOperatingSystemChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckOperatingSystemChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckOperatingSystemChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckOperatingSystemChecksum
    target = OperatingSystemTarget()
    mothers = (FailedCheckSystemComponentChecksum, OperatingSystemAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "operatingSystemAccessError",
        "event": "failed check operating system checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check operating system checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check operating system checksum error"
    }
