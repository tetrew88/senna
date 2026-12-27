"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.failedCheckNetworkMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckNetworkMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckNetworkMonitorChecksum
    target = NetworkMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, NetworkMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "networkMonitorAccessError",
        "event": "failed check network monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check network monitor checksum error"
    }
