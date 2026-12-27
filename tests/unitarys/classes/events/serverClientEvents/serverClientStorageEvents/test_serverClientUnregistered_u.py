"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientUnregistered
    target = ServerClientTarget()
    mothers = (ServerClientStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "serverClientStorageEvent",
        "event": "server client unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client unregistered event",
        "classDescription": "class contained all basic information/functinality of a server client unregistered event"
    }
