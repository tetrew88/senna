"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientUpdated
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleEvent,)
    defaultValues = {
        "eventType": "serverClientLifeCycleEvent",
        "event": "server client updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client updated event",
        "classDescription": "class contained all basic information/functinality of a server client updated event"
    }
