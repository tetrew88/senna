"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerUnregistered
    target = NetworkServerTarget()
    mothers = (NetworkServerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "networkServerStorageEvent",
        "event": "network server unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server unregistered event",
        "classDescription": "class contained all basic information/functinality of a network server unregistered event"
    }
