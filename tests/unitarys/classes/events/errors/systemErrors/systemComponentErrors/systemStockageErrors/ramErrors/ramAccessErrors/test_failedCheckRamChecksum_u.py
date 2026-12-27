"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedCheckRamChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckRamChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckRamChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckRamChecksum
    target = RamTarget()
    mothers = (FailedCheckSystemStockageChecksum, RamAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "ramAccessError",
        "event": "failed check ram checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check ram checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check ram checksum error"
    }
