"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientPriorityError
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "networkClientStateError",
        "event": "network client priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of network client priority error",
        "classDescription": "class contained all basic information/functinality of a network client priority error"
    }
