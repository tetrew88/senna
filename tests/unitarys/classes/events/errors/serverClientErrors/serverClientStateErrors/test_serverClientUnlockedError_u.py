"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientUnlockedError
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "serverClientStateError",
        "event": "server client unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of server client unlocked error",
        "classDescription": "class contained all basic information/functinality of a server client unlocked error"
    }
