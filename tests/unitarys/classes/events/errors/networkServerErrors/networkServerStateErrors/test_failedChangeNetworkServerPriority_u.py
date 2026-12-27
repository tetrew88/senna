"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedChangeNetworkServerPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeNetworkServerPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeNetworkServerPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeNetworkServerPriority
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "networkServerStateError",
        "event": "failed change network server priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change network server priority error",
        "classDescription": "class contained all basic information/functinality of a failed change network server priority error"
    }
