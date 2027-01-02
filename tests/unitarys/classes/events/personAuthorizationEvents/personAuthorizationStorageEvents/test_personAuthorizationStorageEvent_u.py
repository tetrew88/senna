"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationStorageEvent
    target = PersonAuthorizationTarget()
    mothers = (ClassStorageEvent, PersonAuthorizationEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "personAuthorizationStorageEvent",
        "event": "person authorization storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization storage event",
        "classDescription": "class contained all basic information/functinality of a person authorization storage event"
    }
