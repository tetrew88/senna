"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientSaved
    target = NetworkClientTarget()
    mothers = (NetworkClientStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "networkClientStorageEvent",
        "event": "network client saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client saved event",
        "classDescription": "class contained all basic information/functinality of a network client saved event"
    }
