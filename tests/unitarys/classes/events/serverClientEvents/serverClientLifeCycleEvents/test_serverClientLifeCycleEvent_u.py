"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientLifeCycleEvent
    target = ServerClientTarget()
    mothers = (ClassLifeCycleEvent, ServerClientEvent)
    defaultValues = {
        "eventType": "serverClientLifeCycleEvent",
        "event": "server client life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client life cycle event",
        "classDescription": "class contained all basic information/functinality of a server client life cycle event"
    }
