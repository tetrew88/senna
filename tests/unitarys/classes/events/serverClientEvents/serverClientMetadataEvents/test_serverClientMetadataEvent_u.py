"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientMetadataEvent
    target = ServerClientTarget()
    mothers = (ClassMetadataEvent, ServerClientEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "serverClientMetadataEvent",
        "event": "server client metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client metadata event",
        "classDescription": "class contained all basic information/functinality of a server client metadata event"
    }
