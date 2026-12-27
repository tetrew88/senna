"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorActiveError
    target = NetworkMonitorTarget()
    mothers = (MonitorActiveError, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkMonitorStateError",
        "event": "network monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of network monitor active error",
        "classDescription": "class contained all basic information/functinality of a network monitor active error"
    }
