"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostRegistered
    target = HostTarget()
    mothers = (HostStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "hostStorageEvent",
        "event": "host registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host registered event",
        "classDescription": "class contained all basic information/functinality of a host registered event"
    }
