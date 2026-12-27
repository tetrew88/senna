"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientUnlocked
    target = ServerClientTarget()
    mothers = (ServerClientStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "serverClientStateEvent",
        "event": "server client unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client unlocked event",
        "classDescription": "class contained all basic information/functinality of a server client unlocked event"
    }
