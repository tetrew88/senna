"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientLocked
    target = ServerClientTarget()
    mothers = (ServerClientStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "serverClientStateEvent",
        "event": "server client locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client locked event",
        "classDescription": "class contained all basic information/functinality of a server client locked event"
    }
