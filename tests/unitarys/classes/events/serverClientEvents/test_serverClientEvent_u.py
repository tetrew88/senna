"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientEvent
    target = ServerClientTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "serverClientEvent",
        "event": "server client event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client event",
        "classDescription": "class contained all basic information/functinality of all server client event of the core"
    }
