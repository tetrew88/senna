"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedActivateNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkClientStateError",
        "event": "failed activate network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate network client error",
        "classDescription": "class contained all basic information/functinality of a failed activate network client error"
    }
