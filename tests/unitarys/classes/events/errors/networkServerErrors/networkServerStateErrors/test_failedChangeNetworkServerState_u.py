"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedChangeNetworkServerState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeNetworkServerState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeNetworkServerState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeNetworkServerState
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkServerStateError",
        "event": "failed change network server state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change network server state error",
        "classDescription": "class contained all basic information/functinality of a failed change network server state error"
    }
