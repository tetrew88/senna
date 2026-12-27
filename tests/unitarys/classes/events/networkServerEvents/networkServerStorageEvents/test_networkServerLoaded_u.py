"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerLoaded
    target = NetworkServerTarget()
    mothers = (NetworkServerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "networkServerStorageEvent",
        "event": "network server loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server loaded event",
        "classDescription": "class contained all basic information/functinality of a network server loaded event"
    }
