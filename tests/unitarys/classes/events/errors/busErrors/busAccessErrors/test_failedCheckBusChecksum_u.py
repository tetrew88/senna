"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.failedCheckBusChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBusChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBusChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBusChecksum
    target = BusTarget()
    mothers = (BusAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "busAccessError",
        "event": "failed check bus checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bus checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check bus checksum error"
    }
