"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.failedCheckMessageChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckMessageChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMessageChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckMessageChecksum
    target = MessageTarget()
    mothers = (MessageAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "messageAccessError",
        "event": "failed check message checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check message checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check message checksum error"
    }
