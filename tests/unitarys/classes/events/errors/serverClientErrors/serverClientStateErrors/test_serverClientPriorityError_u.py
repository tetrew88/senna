"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientPriorityError
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "serverClientStateError",
        "event": "server client priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of server client priority error",
        "classDescription": "class contained all basic information/functinality of a server client priority error"
    }
