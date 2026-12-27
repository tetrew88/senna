"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientOperationEvent
    target = ServerClientTarget()
    mothers = (ServerClientEvent,)
    defaultValues = {
        "serverClientAction": "",
        "eventType": "serverClientOperationEvent",
        "event": "server client operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client operation event",
        "classDescription": "class contained all basic information/functinality of all server client operation event of the core"
    }
