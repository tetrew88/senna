"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorLockedError
    target = NetworkMonitorTarget()
    mothers = (MonitorLockedError, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkMonitorStateError",
        "event": "network monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of network monitor locked error",
        "classDescription": "class contained all basic information/functinality of a network monitor locked error"
    }
