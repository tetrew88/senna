"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientExpired
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleEvent,)
    defaultValues = {
        "eventType": "serverClientLifeCycleEvent",
        "event": "server client expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client expired event",
        "classDescription": "class contained all basic information/functinality of a server client expired event"
    }
