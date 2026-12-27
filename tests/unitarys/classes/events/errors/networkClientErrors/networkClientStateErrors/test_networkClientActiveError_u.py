"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientActiveError
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkClientStateError",
        "event": "network client active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of network client active error",
        "classDescription": "class contained all basic information/functinality of a network client active error"
    }
