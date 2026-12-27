"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorInactiveError
    target = NetworkMonitorTarget()
    mothers = (MonitorInactiveError, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkMonitorStateError",
        "event": "network monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of network monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a network monitor inactive error"
    }
