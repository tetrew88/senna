"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientStorageEvent
    target = NetworkClientTarget()
    mothers = (ClassStorageEvent, NetworkClientEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "networkClientStorageEvent",
        "event": "network client storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client storage event",
        "classDescription": "class contained all basic information/functinality of a network client storage event"
    }
