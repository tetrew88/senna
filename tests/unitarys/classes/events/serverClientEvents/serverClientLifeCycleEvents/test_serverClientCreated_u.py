"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientCreated
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleEvent,)
    defaultValues = {
        "eventType": "serverClientLifeCycleEvent",
        "event": "server client created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client created event",
        "classDescription": "class contained all basic information/functinality of a server client created event"
    }
