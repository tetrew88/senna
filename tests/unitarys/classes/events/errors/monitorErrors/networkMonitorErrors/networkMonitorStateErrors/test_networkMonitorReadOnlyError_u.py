"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorReadOnlyError
    target = NetworkMonitorTarget()
    mothers = (MonitorReadOnlyError, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkMonitorStateError",
        "event": "network monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of network monitor read only error",
        "classDescription": "class contained all basic information/functinality of a network monitor read only error"
    }
