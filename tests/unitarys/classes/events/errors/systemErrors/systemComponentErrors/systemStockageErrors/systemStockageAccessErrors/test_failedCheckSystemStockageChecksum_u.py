"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedCheckSystemStockageChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSystemStockageChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemStockageChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSystemStockageChecksum
    target = SystemStockageTarget()
    mothers = (FailedCheckSystemComponentChecksum, FailedCheckFolderChecksum, SystemStockageAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemStockageAccessError",
        "event": "failed check system stockage checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system stockage checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check system stockage checksum error"
    }
