"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostLoaded
    target = HostTarget()
    mothers = (HostStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "hostStorageEvent",
        "event": "host loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host loaded event",
        "classDescription": "class contained all basic information/functinality of a host loaded event"
    }
