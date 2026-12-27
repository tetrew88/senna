"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientStateChanged
    target = ServerClientTarget()
    mothers = (ServerClientStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "serverClientStateEvent",
        "event": "server client state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client state changed event",
        "classDescription": "class contained all basic information/functinality of a server client state changed event"
    }
