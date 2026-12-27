"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientDisconnected import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientDisconnected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientDisconnected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientDisconnected
    target = ServerClientTarget()
    mothers = (ServerClientOperationEvent,)
    defaultValues = {
        "serverClientAction": "disconnect",
        "eventType": "serverClientOperationEvent",
        "event": "server client disconnected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client disconnected event",
        "classDescription": "class contained all basic information/functinality of a server client disconnected event"
    }
