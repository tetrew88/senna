"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientSaved
    target = ServerClientTarget()
    mothers = (ServerClientStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "serverClientStorageEvent",
        "event": "server client saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client saved event",
        "classDescription": "class contained all basic information/functinality of a server client saved event"
    }
