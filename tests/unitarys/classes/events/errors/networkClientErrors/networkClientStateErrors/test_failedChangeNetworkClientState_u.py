"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedChangeNetworkClientState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeNetworkClientState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeNetworkClientState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeNetworkClientState
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkClientStateError",
        "event": "failed change network client state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change network client state error",
        "classDescription": "class contained all basic information/functinality of a failed change network client state error"
    }
