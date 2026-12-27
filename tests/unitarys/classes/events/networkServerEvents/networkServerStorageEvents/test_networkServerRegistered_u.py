"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerRegistered
    target = NetworkServerTarget()
    mothers = (NetworkServerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "networkServerStorageEvent",
        "event": "network server registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server registered event",
        "classDescription": "class contained all basic information/functinality of a network server registered event"
    }
