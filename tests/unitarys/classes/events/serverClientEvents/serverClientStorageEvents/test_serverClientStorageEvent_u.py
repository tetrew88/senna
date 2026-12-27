"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientStorageEvent
    target = ServerClientTarget()
    mothers = (ClassStorageEvent, ServerClientEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "serverClientStorageEvent",
        "event": "server client storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client storage event",
        "classDescription": "class contained all basic information/functinality of a server client storage event"
    }
