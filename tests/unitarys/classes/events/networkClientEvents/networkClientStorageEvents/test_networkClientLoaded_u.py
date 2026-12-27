"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientLoaded
    target = NetworkClientTarget()
    mothers = (NetworkClientStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "networkClientStorageEvent",
        "event": "network client loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client loaded event",
        "classDescription": "class contained all basic information/functinality of a network client loaded event"
    }
