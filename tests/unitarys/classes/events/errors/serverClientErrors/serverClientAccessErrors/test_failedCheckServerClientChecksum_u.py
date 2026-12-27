"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.failedCheckServerClientChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckServerClientChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckServerClientChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckServerClientChecksum
    target = ServerClientTarget()
    mothers = (ServerClientAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "serverClientAccessError",
        "event": "failed check server client checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check server client checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check server client checksum error"
    }
