"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostRegistered
    target = ExternalHostTarget()
    mothers = (HostRegistered, ExternalHostStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "externalHostStorageEvent",
        "event": "external host registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host registered event",
        "classDescription": "class contained all basic information/functinality of an external host registered event"
    }
