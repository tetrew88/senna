"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientRegistered
    target = NetworkClientTarget()
    mothers = (NetworkClientStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "networkClientStorageEvent",
        "event": "network client registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client registered event",
        "classDescription": "class contained all basic information/functinality of a network client registered event"
    }
