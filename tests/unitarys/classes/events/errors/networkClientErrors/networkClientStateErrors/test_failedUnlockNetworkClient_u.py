"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedUnlockNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkClientStateError",
        "event": "failed unlock network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock network client error",
        "classDescription": "class contained all basic information/functinality of a failed unlock network client error"
    }
