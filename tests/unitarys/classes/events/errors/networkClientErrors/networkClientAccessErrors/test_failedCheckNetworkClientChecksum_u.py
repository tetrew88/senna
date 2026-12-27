"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.failedCheckNetworkClientChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckNetworkClientChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkClientChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckNetworkClientChecksum
    target = NetworkClientTarget()
    mothers = (NetworkClientAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "networkClientAccessError",
        "event": "failed check network client checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network client checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check network client checksum error"
    }
