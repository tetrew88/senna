"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientInactiveError
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "serverClientStateError",
        "event": "server client inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of server client inactive error",
        "classDescription": "class contained all basic information/functinality of a server client inactive error"
    }
