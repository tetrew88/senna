"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerStorageEvent
    target = NetworkServerTarget()
    mothers = (ClassStorageEvent, NetworkServerEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "networkServerStorageEvent",
        "event": "network server storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server storage event",
        "classDescription": "class contained all basic information/functinality of a network server storage event"
    }
