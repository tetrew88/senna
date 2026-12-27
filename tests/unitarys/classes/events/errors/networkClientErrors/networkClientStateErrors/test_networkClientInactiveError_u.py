"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientInactiveError
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkClientStateError",
        "event": "network client inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of network client inactive error",
        "classDescription": "class contained all basic information/functinality of a network client inactive error"
    }
