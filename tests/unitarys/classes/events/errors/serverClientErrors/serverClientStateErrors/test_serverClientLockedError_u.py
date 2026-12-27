"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientLockedError
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "serverClientStateError",
        "event": "server client locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of server client locked error",
        "classDescription": "class contained all basic information/functinality of a server client locked error"
    }
