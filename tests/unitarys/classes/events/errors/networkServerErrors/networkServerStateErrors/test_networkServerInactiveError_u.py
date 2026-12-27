"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerInactiveError
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkServerStateError",
        "event": "network server inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of network server inactive error",
        "classDescription": "class contained all basic information/functinality of a network server inactive error"
    }
