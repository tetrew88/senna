"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientConformityChecked
    target = ServerClientTarget()
    mothers = (ServerClientStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "serverClientStateEvent",
        "event": "server client conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client conformity checked event",
        "classDescription": "class contained all basic information/functinality of a server client conformity checked event"
    }
