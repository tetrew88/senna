"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostLoaded
    target = ExternalHostTarget()
    mothers = (HostLoaded, ExternalHostStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "externalHostStorageEvent",
        "event": "external host loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host loaded event",
        "classDescription": "class contained all basic information/functinality of an external host loaded event"
    }
