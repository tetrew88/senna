"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.failedCheckInterfaceChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckInterfaceChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckInterfaceChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckInterfaceChecksum
    target = InterfaceTarget()
    mothers = (InterfaceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "interfaceAccessError",
        "event": "failed check interface checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check interface checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check interface checksum error"
    }
