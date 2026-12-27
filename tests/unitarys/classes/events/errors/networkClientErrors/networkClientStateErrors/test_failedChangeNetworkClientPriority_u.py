"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedChangeNetworkClientPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeNetworkClientPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeNetworkClientPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeNetworkClientPriority
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "networkClientStateError",
        "event": "failed change network client priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change network client priority error",
        "classDescription": "class contained all basic information/functinality of a failed change network client priority error"
    }
