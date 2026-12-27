"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedLockNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkClientStateError",
        "event": "failed lock network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock network client error",
        "classDescription": "class contained all basic information/functinality of a failed lock network client error"
    }
