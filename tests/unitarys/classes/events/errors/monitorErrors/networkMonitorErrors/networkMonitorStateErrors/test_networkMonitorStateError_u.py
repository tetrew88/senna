"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorStateError
    target = NetworkMonitorTarget()
    mothers = (MonitorStateError, NetworkMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkMonitorStateError",
        "event": "network monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor state error",
        "classDescription": "class contained all basic information/functinality of a network monitor state error"
    }
