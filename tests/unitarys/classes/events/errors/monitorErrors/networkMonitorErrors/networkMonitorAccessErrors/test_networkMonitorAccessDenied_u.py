"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.networkMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorAccessDenied
    target = NetworkMonitorTarget()
    mothers = (MonitorAccessDenied, NetworkMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "networkMonitorAccessError",
        "event": "network monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of network monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a network monitor access denied error"
    }
