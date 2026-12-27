"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostSaved
    target = ExternalHostTarget()
    mothers = (HostSaved, ExternalHostStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "externalHostStorageEvent",
        "event": "external host saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host saved event",
        "classDescription": "class contained all basic information/functinality of an external host saved event"
    }
