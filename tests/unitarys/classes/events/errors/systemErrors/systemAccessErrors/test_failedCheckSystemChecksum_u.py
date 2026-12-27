"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedCheckSystemChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSystemChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSystemChecksum
    target = SystemTarget()
    mothers = (SystemAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemAccessError",
        "event": "failed check system checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check system checksum error"
    }
