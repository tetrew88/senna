"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedCheckSystemComponentChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSystemComponentChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemComponentChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSystemComponentChecksum
    target = SystemComponentTarget()
    mothers = (SystemComponentAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemComponentAccessError",
        "event": "failed check system component checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system component checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check system component checksum error"
    }
