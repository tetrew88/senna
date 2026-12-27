"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientAccessEvents.serverClientAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientAccessEvent
    target = ServerClientTarget()
    mothers = (ClassAccessEvent, ServerClientEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "serverClientAccessEvent",
        "event": "server client access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client access event",
        "classDescription": "class contained all basic information/functinality of a server client access event"
    }
