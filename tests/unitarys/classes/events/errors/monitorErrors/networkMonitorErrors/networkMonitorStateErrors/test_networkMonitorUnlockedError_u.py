"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorUnlockedError
    target = NetworkMonitorTarget()
    mothers = (MonitorUnlockedError, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkMonitorStateError",
        "event": "network monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of network monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a network monitor unlocked error"
    }
