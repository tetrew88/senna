"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientModificationDenied
    target = ServerClientTarget()
    mothers = (ServerClientStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "serverClientStateEvent",
        "event": "server client modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of server client modification denied event",
        "classDescription": "class contained all basic information/functinality of a server client modification denied event"
    }
