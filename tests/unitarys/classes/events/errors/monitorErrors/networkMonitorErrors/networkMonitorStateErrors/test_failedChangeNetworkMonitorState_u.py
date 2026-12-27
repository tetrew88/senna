"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedChangeNetworkMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeNetworkMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeNetworkMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeNetworkMonitorState
    target = NetworkMonitorTarget()
    mothers = (FailedChangeMonitorState, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkMonitorStateError",
        "event": "failed change network monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change network monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change network monitor state error"
    }
