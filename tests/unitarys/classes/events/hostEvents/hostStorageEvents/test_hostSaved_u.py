"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostSaved
    target = HostTarget()
    mothers = (HostStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "hostStorageEvent",
        "event": "host saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host saved event",
        "classDescription": "class contained all basic information/functinality of a host saved event"
    }
