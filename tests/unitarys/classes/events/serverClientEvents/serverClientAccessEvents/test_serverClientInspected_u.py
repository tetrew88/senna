"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientAccessEvents.serverClientInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientInspected
    target = ServerClientTarget()
    mothers = (ServerClientAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "serverClientAccessEvent",
        "event": "server client inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client inspected event",
        "classDescription": "class contained all basic information/functinality of a server client inspected event"
    }
