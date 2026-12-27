"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientActiveError
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "serverClientStateError",
        "event": "server client active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of server client active error",
        "classDescription": "class contained all basic information/functinality of a server client active error"
    }
