"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostUnregistered
    target = ExternalHostTarget()
    mothers = (HostUnregistered, ExternalHostStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "externalHostStorageEvent",
        "event": "external host unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host unregistered event",
        "classDescription": "class contained all basic information/functinality of an external host unregistered event"
    }
