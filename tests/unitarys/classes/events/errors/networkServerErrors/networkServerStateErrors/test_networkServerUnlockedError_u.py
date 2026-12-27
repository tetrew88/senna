"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerUnlockedError
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkServerStateError",
        "event": "network server unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of network server unlocked error",
        "classDescription": "class contained all basic information/functinality of a network server unlocked error"
    }
