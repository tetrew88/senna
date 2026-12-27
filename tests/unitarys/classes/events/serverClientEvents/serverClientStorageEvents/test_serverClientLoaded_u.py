"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientLoaded
    target = ServerClientTarget()
    mothers = (ServerClientStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "serverClientStorageEvent",
        "event": "server client loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client loaded event",
        "classDescription": "class contained all basic information/functinality of a server client loaded event"
    }
