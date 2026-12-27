"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientRegistered
    target = ServerClientTarget()
    mothers = (ServerClientStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "serverClientStorageEvent",
        "event": "server client registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client registered event",
        "classDescription": "class contained all basic information/functinality of a server client registered event"
    }
