"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.networkMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorAccessError
    target = NetworkMonitorTarget()
    mothers = (MonitorAccessError, NetworkMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "networkMonitorAccessError",
        "event": "network monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of network monitor access error",
        "classDescription": "class contained all basic information/functinality of a network monitor access error"
    }
