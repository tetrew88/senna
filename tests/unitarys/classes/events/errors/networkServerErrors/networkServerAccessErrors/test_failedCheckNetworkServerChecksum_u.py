"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.failedCheckNetworkServerChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckNetworkServerChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkServerChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckNetworkServerChecksum
    target = NetworkServerTarget()
    mothers = (NetworkServerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "networkServerAccessError",
        "event": "failed check network server checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network server checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check network server checksum error"
    }
