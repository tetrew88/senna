"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientInitialized
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleEvent,)
    defaultValues = {
        "eventType": "serverClientLifeCycleEvent",
        "event": "server client initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client initialized event",
        "classDescription": "class contained all basic information/functinality of a server client initialized event"
    }
