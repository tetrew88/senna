"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientStateError
    target = ServerClientTarget()
    mothers = (ClassStateError, ServerClientError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "serverClientStateError",
        "event": "server client state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client state error",
        "classDescription": "class contained all basic information/functinality of all server client state error of the core"
    }
