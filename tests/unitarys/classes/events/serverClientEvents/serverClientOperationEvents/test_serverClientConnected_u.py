"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientConnected import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientConnected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientConnected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientConnected
    target = ServerClientTarget()
    mothers = (ServerClientOperationEvent,)
    defaultValues = {
        "serverClientAction": "connect",
        "eventType": "serverClientOperationEvent",
        "event": "server client connected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client connected event",
        "classDescription": "class contained all basic information/functinality of a server client connected event"
    }
