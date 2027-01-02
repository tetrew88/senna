"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationRegistered
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "personAuthorizationStorageEvent",
        "event": "person authorization registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization registered event",
        "classDescription": "class contained all basic information/functinality of a person authorization registered event"
    }
