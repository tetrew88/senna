"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedDisableNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkClientStateError",
        "event": "failed disable network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable network client error",
        "classDescription": "class contained all basic information/functinality of a failed disable network client error"
    }
