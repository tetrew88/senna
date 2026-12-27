"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostStorageEvent
    target = HostTarget()
    mothers = (ClassStorageEvent, HostEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "hostStorageEvent",
        "event": "host storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host storage event",
        "classDescription": "class contained all basic information/functinality of a host storage event"
    }
