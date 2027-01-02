"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationUnregistered
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "personAuthorizationStorageEvent",
        "event": "person authorization unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization unregistered event",
        "classDescription": "class contained all basic information/functinality of a person authorization unregistered event"
    }
