"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostUnregistered
    target = HostTarget()
    mothers = (HostStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "hostStorageEvent",
        "event": "host unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host unregistered event",
        "classDescription": "class contained all basic information/functinality of a host unregistered event"
    }
