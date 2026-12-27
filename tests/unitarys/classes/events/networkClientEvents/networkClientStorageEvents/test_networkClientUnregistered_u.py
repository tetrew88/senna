"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientUnregistered
    target = NetworkClientTarget()
    mothers = (NetworkClientStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "networkClientStorageEvent",
        "event": "network client unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client unregistered event",
        "classDescription": "class contained all basic information/functinality of a network client unregistered event"
    }
