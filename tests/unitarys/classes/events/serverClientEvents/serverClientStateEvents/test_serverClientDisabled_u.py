"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientDisabled
    target = ServerClientTarget()
    mothers = (ServerClientStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "serverClientStateEvent",
        "event": "server client disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client disabled event",
        "classDescription": "class contained all basic information/functinality of a server client disabled event"
    }
