"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientStateEvent
    target = ServerClientTarget()
    mothers = (ClassStateEvent, ServerClientEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "serverClientStateEvent",
        "event": "server client state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client state event",
        "classDescription": "class contained all basic information/functinality of a server client state event"
    }
