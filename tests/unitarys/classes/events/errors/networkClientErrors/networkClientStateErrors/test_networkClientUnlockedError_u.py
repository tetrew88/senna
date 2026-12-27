"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientUnlockedError
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkClientStateError",
        "event": "network client unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of network client unlocked error",
        "classDescription": "class contained all basic information/functinality of a network client unlocked error"
    }
