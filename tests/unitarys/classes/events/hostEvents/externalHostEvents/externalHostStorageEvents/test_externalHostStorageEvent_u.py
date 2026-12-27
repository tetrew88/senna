"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostStorageEvent
    target = ExternalHostTarget()
    mothers = (HostStorageEvent, ExternalHostEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "externalHostStorageEvent",
        "event": "external host storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host storage event",
        "classDescription": "class contained all basic information/functinality of an external host storage event"
    }
