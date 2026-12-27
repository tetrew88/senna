"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientPriorityChanged
    target = ServerClientTarget()
    mothers = (ServerClientStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "serverClientStateEvent",
        "event": "server client priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client priority changed event",
        "classDescription": "class contained all basic information/functinality of a server client priority changed event"
    }
