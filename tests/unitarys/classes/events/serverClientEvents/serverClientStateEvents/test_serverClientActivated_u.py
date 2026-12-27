"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientActivated
    target = ServerClientTarget()
    mothers = (ServerClientStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "serverClientStateEvent",
        "event": "server client activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client activated event",
        "classDescription": "class contained all basic information/functinality of a server client activated event"
    }
