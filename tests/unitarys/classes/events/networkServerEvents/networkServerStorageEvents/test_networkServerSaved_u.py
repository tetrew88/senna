"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerSaved
    target = NetworkServerTarget()
    mothers = (NetworkServerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "networkServerStorageEvent",
        "event": "network server saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server saved event",
        "classDescription": "class contained all basic information/functinality of a network server saved event"
    }
