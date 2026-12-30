"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.failedCheckElementStorageChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckElementStorageChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckElementStorageChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckElementStorageChecksum
    target = ElementStorageTarget()
    mothers = (ElementStorageAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "elementStorageAccessError",
        "event": "failed check element storage checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check element storage checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check element storage checksum error"
    }